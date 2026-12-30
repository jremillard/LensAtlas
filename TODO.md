# What to work on next

The search for more patents was stopped on 2026-12-30. This page says how to go on. Read
[FORMAT.md](FORMAT.md) and [ADDING.md](ADDING.md) first: every rule for a `lens.md` is there.

`main` has 42,851 lenses. Each was compared with its patent by a second AI
([catalog/checked.csv](catalog/checked.csv)) and traced with TrueRay ([catalog/ray_check.md](catalog/ray_check.md)), except
US7133217B2 embodiments 1 and 2 and the example of US6317246B1, which have no TrueRay file.

## 1. Second check of 842 lenses that are already written

They are complete, but only on the branch
[`unchecked-lenses`](https://github.com/jremillard/LensAtlas/tree/unchecked-lenses), which is otherwise the same as
`main` of 2026-12-30. They come from 186 patents after 2006, mostly zoom lenses, and have no models or Zemax files yet.
If `main` has changed since, merge it into the branch first. This lists them:

```
python - <<'END'
import csv, pathlib
done = {r["lens"] for r in csv.DictReader(open("catalog/checked.csv"))}
for p in sorted(pathlib.Path("designs").rglob("lens.md")):
    k = p.parent.relative_to("designs").as_posix()
    if k not in done:
        print(k)
END
```

| group | lenses | what is still missing |
|---|---:|---|
| 176 | 188 | tables were compared by a script; a few examples of each patent have to be read, with stop, aperture and field |
| 177 | 157 | tables and focal lengths are checked and 16 corrected; stop, aperture and field are not |
| 179 | 193 | everything |
| 180 | 164 | everything |
| 181 | 140 | everything |

The check: compare every number with `text.md`; look for the stop, aperture and field in the running text and not only in
the table; recalculate the printed values with `python tools/check_first_order.py`; trace rays to see whether the picture is
sharp. Whoever checks must not be the one who read the lens. Add a line to `catalog/checked.csv`, then move the lens to `main`.

## 2. Patents that nobody has read yet

[catalog/to_read.csv](catalog/to_read.csv) has 914 US patents after 2006 with about 3,860 lens tables in their text. The
table program could not take them, so an AI or a person has to read them. In this order:

1. 40 patents with special lenses: eyepieces, projection, prisms, displays
2. 45 with special lenses and zooms
3. 574 with zoom lenses
4. 255 with camera and phone lenses

Many tables repeat a lens of another patent. Run `python tools/find_duplicates.py` before writing, not after.

## 3. Patents whose tables exist only as page images

- About 60 microscope patents from before 1976. These are the most interesting ones.
- About 3,300 patents before 2006 and 740 after it: in [catalog/examined.csv](catalog/examined.csv) with
  *look at the PDF*. A lens table can only be in the pictures, but many of these have none.
- About 200 used or rejected patents where one lost digit or minus sign has to be read from the page. `look_again` says
  *page image* and the place.

The page server of the US patent office refused all requests from 2026-12-29 on ("too many requests"). Try a single page
first, and go slowly. Never fetch lists of patents from Google Patents by script: its terms don't allow it.

## 4. Phone lenses

About 2,500 tables of phone lenses could not be solved by the program. Known causes, all of which can be fixed:

- the focal length stands only in the text (about 900 tables)
- the rays do not meet, mostly because a minus sign or an exponent is lost in the text (about 900)
- a distance could not be read (about 400)
- headings such as "2nd Surface / 4th Surface" (Kantatsu, Tokyo Visionary), exponents such as "E+3000", hyphens at the
  end of a number (Fujifilm)
- normalized aspheric terms without a printed radius (46 patents, for example of Zhejiang Sunny): not usable at all

## 5. Known open points in lenses that are here

- [catalog/ray_open.csv](catalog/ray_open.csv): every printed value that TrueRay does not reach, and every lens that is
  not sharp. 137,227 printed values agree, 7,097 differ and 286 did not settle. The notes of the lenses explain 6,681 of
  the differences; the other 416 are the ones to look at first.
- US12736731B2, tables 3 and 7: the aspheric terms are probably normalized and were taken as plain ones.
- US12111448B2, embodiment 4: one exponent and the focal length are doubtful.
- US8369029B2: embodiments 3, 4 and 9 are missing.
- FORMAT.md has no form for volume holograms, cones and birefringent lenses.
- The column `look_again` of `catalog/examined.csv` names examples that were left out and why.

## 6. Benchmarks

- [benchmarks/missing_models.csv](benchmarks/missing_models.csv): 5,511 lenses without a model or a Zemax file.
  Worth the most: mirrors with tilts, freeform, diffractive and gradient-index lenses, because these surfaces test a package the hardest.
- 2,187 values are `not calculated`, although the packages may be able to: mostly the angular magnification and the
  convergence of finders and telescopes, and values in terms of single lens groups.
- After every new or changed lens: write the models, run `benchmarks/run.py`, write the Zemax file, then run
  `tools/update_readme.py` and `tools/update_prescriptions.py`.

## 7. Other countries

- Taiwan: `cloud.tipo.gov.tw` publishes its patents under an open license that asks for a credit line. Not started.
- Europe: the terms of the patent office don't allow publishing the texts here. Japan and China: no usable source found.

## Tools and notes outside this repository

The programs that read tables, the drafts of unread patents, the notes of each check and the program that wrote the models are
throwaway code. By decision they are not in this repository. They are in the files of the Claude project "Optics", in
`lensatlas-missing/`:

| folder | what |
|---|---|
| `byhand/README.md` | how to read a patent by AI, with the usual misprints; `drafts-30/` and `drafts-31/` hold what the program read from the patents of point 2 |
| `checks/README.md` | how the second check works; `part-176.txt` to `part-181.txt` are the groups of point 1, `part-176-tools/` compares tables with the text |
| `checks/UNREAD-BLOCKS.md` | the patents of point 2 in portions for one session each |
| `phone/` | the program for phone lenses |
| `bench/` | the program that writes the Optiland and RayOptics models and the Zemax files |
| `tools/` | join branches, and move only the checked lenses to `main` |

Everything can be done without them, only more slowly.
