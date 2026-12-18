# Second Skin

[Read Chapter 1 · Scenes 01–05](docs/01-six-weeks.md) · [Visual guide](docs/ART_DIRECTION.md) · [Download Windows v0.9](https://github.com/jtrivel/second-skin/raw/refs/heads/windows-preview/SecondSkin-0.9-win.zip)

[LoRA training · separate chat handoff](LORA_TRAINING.md)

A choice-driven Ren’Py visual novel for adults. At eighteen, the protagonist gets to decide who sees which side of him. Years later, the people he met still remember what he told them.

**Start here next time → [Current handoff](STATUS.md) · [Chapter tasks](TODO.md) · [Story bible](docs/STORY.md)**

[Writing guide](docs/WRITING_GUIDE.md) · [Research and examples](docs/RESEARCH.md) · [Choice ledger](docs/CHOICES.md)

## Development

The [illustrated opening](game/chapters/six_weeks.rpy) contains all five Sunday–Monday scenes and five decisions. This 18+ preview uses candid language and non-explicit artwork. The earlier Friday prototype is archived in the source tree.

### Play the opening

Sign in to GitHub and download the Windows ZIP above. Extract the entire folder and run SecondSkin.exe. Click Start game, type a name or accept Alex and press Enter. Click to advance. Press V during dialogue to expand the art and click to return. Start a new game for the revised shots. Use Save and Load at the top right. Esc opens settings for display, transitions and text speed. F toggles full screen. This version uses separate saves from 0.6 and ends on Monday night. No SDK or image models required.

To run from source, open this repository as a project with Ren’Py 8.3.7. See [production notes](docs/01-shots.md) for differences from the planned shots.

| Chapter | Age | State | Planning notes |
| --- | --- | --- | --- |
| 01 · The Last Summer | 18 | Opening preview | [Screenplay](docs/01-six-weeks.md) |
| 02 | 18–19 | Open | Plan the move to university. |

## Returning to the project

Open this repository in Codex and ask “Read STATUS.md and continue Second Skin from the next task.” The handoff records where development stopped. The [choice ledger](docs/CHOICES.md) records what can differ between playthroughs. The [change log](CHANGELOG.md) records how the project evolved.

## Chapter workflow

1. Write a short outline with an opening problem, decisions, and a payoff. Identify which facts depend on earlier choices.
2. Draft the dialogue, then implement it under `game/chapters/`. Keep shared state in `game/state.rpy` and the entry point in `game/script.rpy` once development starts.
3. Run Ren’Py lint, play each materially different branch, and test an earlier save when available.
4. Update the handoff and choice ledger in the same commit as the chapter. Tag tested chapter releases so an earlier version can be recovered.

Keep source, approved assets and production notes in this private repository. Keep personal saves, credentials, build outputs and the SDK outside version control.

### Typography

Anton and Lato are bundled with their SIL Open Font Licenses in [game/fonts](game/fonts/).
