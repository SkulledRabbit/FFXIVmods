# SkulledRabbit's FFXIV plugins

My [Dalamud](https://github.com/goatcorp/Dalamud) plugins for FINAL FANTASY XIV, all in one place. Add one link and you can install any of them, with updates.

> [!IMPORTANT]
> **The code and documentation for these plugins were written by Claude, Anthropic's AI model.** The ideas and the decisions about how they should behave are mine. Each project page explains how that plugin works.

## Install

You need [XIVLauncher](https://goatcorp.github.io/) with Dalamud.

1. In game, type `/xlsettings` and open the **Experimental** tab.
2. Under **Custom Plugin Repositories**, paste this link, press **+**, and save:

   ```
   https://raw.githubusercontent.com/SkulledRabbit/FFXIVmods/main/repo.json
   ```
3. Type `/xlplugins`, search for the plugin you want, and install it.

**Already have one of these from its own link?** Dalamud only updates a plugin through the link it was installed from. To switch, uninstall the plugin without deleting its settings, remove the old link, and install it again from this one.

## Plugins

<!-- plugins -->

### [Clothing Damage](https://github.com/SkulledRabbit/ClothingDamage)

**Your clothes tear as you take damage, showing your own modded body underneath.**

Adds random holes, slashes and claw marks to your character's gear as you lose health or durability, showing whichever body you have installed underneath, until the gear is destroyed. Torn gloves and boots show the sleeves and trousers inside them. Draw your own tears, or sew them up in a small game that makes your gear stronger. Can be set for everyone, for roles and for single jobs. Needs Penumbra. Players paired with you in Lightless Sync or Sundouleia can see it too.

[Project page and guide](https://github.com/SkulledRabbit/ClothingDamage#readme) · Needs Penumbra · Command: `/clothingdamage` · Version 0.11.11.0

### [Tail Tailor](https://github.com/SkulledRabbit/TailTailor)

**Cuts a neat hole for your tail into whatever you wear.**

Makes a hole for your tail in tops and bottoms when you change gear, with a hem, piping, metal ring, stitches, studs or a ribbon bow around it. Fits itself to your tail, and size, position, shape and border can all be changed, also for single pieces. Needs Penumbra. Works together with Clothing Damage. Players paired with you in Lightless Sync or Sundouleia can see it too.

[Project page and guide](https://github.com/SkulledRabbit/TailTailor#readme) · Needs Penumbra · Command: `/tailtailor` · Version 1.4.4.0

### [Owned Loot](https://github.com/SkulledRabbit/OwnedLoot)

**Makes LazyLoot skip gear you already own.**

Scans your armoire, glamour dresser, bags, armoury chest, saddlebags and retainers, and keeps matching skip rules in LazyLoot's item list.

Use /ownedloot to open the window.

[Project page and guide](https://github.com/SkulledRabbit/OwnedLoot#readme) · Needs LazyLoot · Command: `/ownedloot` · Version 1.2.0.0

### [VFX Opacity](https://github.com/SkulledRabbit/VFXOpacity)

**Fades battle effects instead of turning them off.**

Separate opacity sliders for your own battle effects, your party's and everyone else's. Enemy effects, target markers, tethers and ground telegraphs are left alone.

[Project page and guide](https://github.com/SkulledRabbit/VFXOpacity#readme) · Command: `/vfxopacity` · Version 0.1.0.0

<!-- /plugins -->

## Good to know

- Problems and ideas belong on the page of the plugin they're about.
- Big game patches break plugins for a while. Each one has to be checked and rebuilt first.
- Third-party tools are against the game's terms of service. Use these at your own risk.

## For me: adding a plugin

Add a line to [`plugins.json`](plugins.json). The plugin's repository needs a `repo.json` of its own. `needs` and `command` are optional.

About every half hour, GitHub collects each plugin's `repo.json` into the one here and updates the list above. To do it right away, open **Actions**, choose **Combine plugin lists**, and press **Run workflow**. Edits between the `plugins` markers in this README are overwritten.

---

These projects aren't affiliated with Square Enix, Anthropic, or the plugins they work with. FINAL FANTASY is a registered trademark of Square Enix Holdings Co., Ltd.
