# Hoshi de Hakken!! Tamagotchi: English translation

A fan-made English translation of **Hoshi de Hakken!! Tamagotchi** (星でハッケン!!たまごっち), a Japan-only PlayStation game by Bandai.
Explore Planet Tamagotchi with Mikachu and Professor Banzo, make friends with the Tamagotchi you meet, then raise, study and breed them.

| Title screen | The story begins | A bumpy landing | The Mogurun!? |
|:---:|:---:|:---:|:---:|
| ![Title screen with the redrawn English logo](images/01-title.png) | ![Professor Banzo sends Mikachu to Planet Tamagotchi](images/02-story.png) | ![Banzo and Mikachu thrown about, shouting What's this?!](images/03-whats-this.png) | ![Mikachu surprised by the Mogurun](images/04-mogurun.png) |
| **Field Map** | **Friendship Chance** | **Carnival** | **Shuffle Game** |
| ![Map of the planet with a You are here speech bubble](images/05-field-map.png) | ![Choosing to dance, sing, kiss or do magic for a wild Tamagotchi](images/06-friendship-chance.png) | ![The carnival menu with three games](images/07-carnival.png) | ![A hit in the Shuffle Game](images/08-shuffle-game.png) |
| **Timing Hammer Game** | **Balloon Catch Game** | **Breeding Room** | **Choose a Tamagotchi** |
| ![A Tamagotchi swinging a hammer at the strength tester](images/09-timing-hammer.png) | ![A Tamagotchi on a tightrope among balloons](images/10-balloon-catch.png) | ![Two Tamagotchi and a big heart](images/11-breeding-room.png) | ![The research screen's grid of Tamagotchi](images/12-choose-a-tamagotchi.png) |

## What is translated

- **Text:** dialogue, menus, the guide, diary, creature names, research data and memory card messages.
- **Story scenes:** the subtitles, including the big comic lettering.
- **Graphics:** signs, headings, buttons and labels drawn into the pictures.
- **Logo:** redrawn as "Found on a Planet!! Tamagotchi" in the hand-cut style of the original.
- **Name entry:** English letters in upper and lower case, plus numbers and symbols.
- **Letter spacing:** the text code was changed so that English letters have their natural widths.
- **Bug fix:** some screens of the original game could freeze; this is fixed.

## How to play

You need your own copy of the Japanese game (SLPS-01250) as a BIN/CUE disc image. **No game files are included here, so please don't ask for them.**

| Original `.bin` | |
|---|---|
| Size | 200,277,504 bytes |
| CRC32 | `C3832377` |
| SHA-1 | `e806b6c0ba8654e0367103031db8deeadceeca6a` |

1. Download the `.ppf` file from the [`patch`](patch) folder.
2. Open a patcher that supports PPF 3.0, such as [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in your browser.
3. Choose a copy of your original `.bin` and the patch, then apply it.
4. Name the new file `Hoshi de Hakken!! Tamagotchi (English).bin`.
5. In the same folder, make a text file called `Hoshi de Hakken!! Tamagotchi (English).cue` containing:

```
FILE "Hoshi de Hakken!! Tamagotchi (English).bin" BINARY
  TRACK 01 MODE2/2352
    INDEX 01 00:00:00
```

6. Open the `.cue` file in a PlayStation emulator.

If you have Python 3, you can download this whole repository and use the included script instead. It checks your disc image, applies the patch and makes the `.cue`:

    python3 apply_patch.py "Original.bin" patch/hoshi-de-hakken-tamagotchi-english-v1.2.ppf "Hoshi de Hakken!! Tamagotchi (English).bin"

The patched file should be 200,277,504 bytes with CRC32 `C11157B0` and SHA-1 `898ca6d9fc6976e869dc633bd09601f27c917119`. A PPF patch cannot check your file by itself, so compare the numbers if something goes wrong.

## Testing

Tested in Beetle PSX and played in DuckStation. Many screens were checked by jumping straight to them with test saves, not by playing the whole game from start to finish.

## Known issues

- Not tried on a real PlayStation.
- Not yet seen in the running game: two-player events, race and relay finals, riding the bike, Shutter Chance, the top two Prize Draw prizes, the death scene, the runaway letter, and some scolding, toilet and memory card error messages.
- The trailers for other Bandai games in Extras, and a few tiny scribbles on the title picture, are still in Japanese.
- Signs on buildings use the game's own made-up alphabet and were left alone.
- A few diary entries (78, 106, 113 and 203) and the spelling of staff names in the credits are best guesses.
- Savestates only work with the version they were made in. Normal memory card saves are fine.

Found a bug or some leftover Japanese? Please open an [issue](../../issues) and say where you were in the game. A screenshot helps a lot.

## Changes

- **v1.2:** Redrew the story subtitles with cleaner, more even letters, and removed the last stray pixels from the shouted lines and the title logo.
- **v1.1:** Cleaned up small flaws in the title logo, the Carnival heading, "Choose a Tamagotchi" and "What's this?!".
- **v1.0:** First public release.

## Credits

- **fursoftware:** project and testing
- **Claude (Anthropic):** translation, lettering, programming and testing
- **Beetle PSX** and **DuckStation**, used for testing

This is an unofficial, non-commercial fan project. It is not affiliated with or endorsed by Bandai or anyone else who made the game.
Tamagotchi and the original game belong to their respective owners.
