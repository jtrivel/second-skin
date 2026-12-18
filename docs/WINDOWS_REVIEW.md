# Windows v0.9 security review

**Release on hold.** Microsoft Defender blocked the download of SecondSkin-0.9-win.zip as Trojan:Script/Ulthar.A!ml (2147751841). The reported removal succeeded. The event identified the archive without naming a member. Leave protection enabled and do not run or restore the archive.

## Evidence

- The published ZIP at windows-preview commit e2fc1c1 has SHA-256 `7094bf5fc635dbdbf4157440bca5654d0dcc97970b27e018dcc0554d8426c4b7`. It matches the original local build. No copy from the affected PC was available to hash.
- The original Linux SDK tarball matches the [official Ren’Py 8.3.7 SHA-256](https://www.renpy.org/dl/8.3.7/checksums.txt), `13a221c1e2ac6730e7d369fef93153b79940fa8ae3ec3660abd94c67dea58f4e`. All 12 EXE and DLL files match files in that SDK.
- Reviewed the six game scripts from main commit 7955fbd. The custom Python handles panel layout, the Ren’Py UI and story state. No external command execution, network calls or dynamic code loading found in game code.
- Rebuilt from that commit using a fresh extraction of the verified SDK, a separate home directory and the same Windows package settings. Excluded the unused v0.7 numbered sheets as in the release. No compiled game scripts or caches were imported from the published ZIP.
- Both ZIPs passed CRC checks. The 1,615 file paths agree. Of these, 1,527 files match byte for byte, including all game sources, bundled art, fonts, the Windows speech helper and the two audio JS files.
- The other 88 files comprise 70 compiled Ren’Py scripts, 14 Python caches, three Ren’Py caches and build_info.json. The two serialized script records per compiled Ren’Py file matched at the opcode and argument level after normalizing time-based statement IDs and screen serials. See renpy/script.py and renpy/sl2/slast.py. The build metadata differs in time. Full equivalence of the 17 caches remains unverified.

## Decision

No clear evidence of injected code surfaced. This comparison cannot rule out malware or confirm a false positive. Defender was unavailable on the Linux builder. The separate audit build remains unpublished. Keep the download on hold pending review of the original detection. A [Microsoft software developer submission](https://www.microsoft.com/en-us/wdsi/filesubmission) would disclose the private archive to Microsoft and requires creator approval. No files have been submitted.
