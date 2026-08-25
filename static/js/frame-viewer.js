/**
 * Wraps video.js with two extra control-bar buttons and left/right arrow-key
 * bindings for stepping through a paused video one frame at a time.
 *
 * Usage: <video class="video-js frame-viewer" data-frame-rate="30" ...>
 */
(function (videojs) {
  "use strict";

  var Button = videojs.getComponent("Button");

  function stepFrame(player, frameRate, direction) {
    var frameTime = 1 / frameRate;
    var duration = player.duration();
    var target = player.currentTime() + direction * frameTime;

    if (isFinite(duration)) {
      target = Math.min(target, duration);
    }

    player.pause();
    player.currentTime(Math.max(0, target));
  }

  class PreviousFrameButton extends Button {
    constructor(player, options) {
      super(player, options);
      this.controlText("Previous frame");
      this.addClass("vjs-previous-frame-button");
    }
    handleClick() {
      stepFrame(this.player(), this.options_.frameRate, -1);
    }
  }

  class NextFrameButton extends Button {
    constructor(player, options) {
      super(player, options);
      this.controlText("Next frame");
      this.addClass("vjs-next-frame-button");
    }
    handleClick() {
      stepFrame(this.player(), this.options_.frameRate, 1);
    }
  }

  videojs.registerComponent("PreviousFrameButton", PreviousFrameButton);
  videojs.registerComponent("NextFrameButton", NextFrameButton);

  videojs.registerPlugin("frameSeeking", function (options) {
    var player = this;
    var frameRate = (options && options.frameRate) || 30;

    player.ready(function () {
      var controlBar = player.getChild("controlBar");
      var playToggle = controlBar.getChild("playToggle");
      var insertAt = playToggle
        ? controlBar.children().indexOf(playToggle) + 1
        : 1;

      controlBar.addChild("PreviousFrameButton", { frameRate: frameRate }, insertAt);
      controlBar.addChild("NextFrameButton", { frameRate: frameRate }, insertAt + 1);
    });

    player.on("keydown", function (event) {
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") {
        return;
      }
      // Let a focused control (e.g. the seek bar) handle its own arrow keys.
      if (event.target.closest && event.target.closest(".vjs-control-bar")) {
        return;
      }
      if (!player.paused()) {
        return;
      }

      event.preventDefault();
      stepFrame(player, frameRate, event.key === "ArrowLeft" ? -1 : 1);
    });
  });

  document.addEventListener("DOMContentLoaded", function () {
    var elements = document.querySelectorAll(".frame-viewer");

    elements.forEach(function (el) {
      var frameRate = parseFloat(el.getAttribute("data-frame-rate")) || 30;

      videojs(el, {
        controls: true,
        fluid: true,
        preload: "metadata",
      }).ready(function () {
        this.frameSeeking({ frameRate: frameRate });
      });
    });
  });
})(window.videojs);
