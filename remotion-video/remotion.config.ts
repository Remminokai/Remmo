import { existsSync } from "node:fs";
import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);

// Cloud sessions ship a browser already, so Remotion need not download one.
const cloudBrowser = "/opt/pw-browsers/chromium_headless_shell";
if (existsSync(cloudBrowser)) Config.setBrowserExecutable(cloudBrowser);
