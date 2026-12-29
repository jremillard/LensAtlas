# Adding lenses

Read [FORMAT.md](FORMAT.md) first. It says what a `lens.md` contains.

## 1. Was it looked at before?

`catalog/examined.csv` lists every patent and paper that was examined, used or not. Ask it first, so
that nothing is read twice:

```
python tools/examined.py US9128273 "US 6,310,731" 10.3390/mi15010064
python tools/examined.py --owner Zeiss --verdict unread
python tools/examined.py --feature zernike
```

| verdict | meaning |
|---|---|
| used | at least one of its lenses is in `designs/` |
| duplicate | its usable lenses are in `designs/` from another source |
| rejected | it has lens tables, but they failed the checks. `reason` says which ones |
| unread | it may have usable lenses, but the program could not read them |
| not useful | it has nothing that a simulation can be compared with |

`look_again` says if another look can be worth it:

- *no*: don't open it again.
- *read by AI or person*: the text has numbers that the program did not understand. Most patents before
  2001 are like this, because the patent office's text of them has no real tables.
- *look at the PDF*: the text has no numbers, so the tables are only pictures.

`read_by` says who made the verdict. A verdict of the program is not proof of a mistake in the patent.

**Every source that you look at gets a line here, above all if you don't use it.** Write the reason so
that it can be understood in a year. Columns: `source` (US9128273B2, or a DOI), `published`, `owner`,
`title`, `verdict`, `lenses` (how many are in `designs/`), `reason`, `look_again`, `special_features`,
`read_by` (`AI` or `person`) and `examined` (the date).

## 2. Is it worth adding?

A useful lens has a complete prescription and at least one printed result: a focal length, back focus,
image height, Strehl ratio, wavefront error, ray angle or a plot that can be read. Lenses with kinds of
surfaces that are rare here are worth the most. The README has the counts.

## 3. One lens, by hand

1. Make the folders: `designs/<country>/<number without its last three digits>/<full number>/<lens>/`,
   for papers `designs/papers/<year>/<DOI with _ for />/<lens>/`.

   ```
   designs/US/9128/US9128273B2/source.md
                               text.md
                               figures/fig-1.png
                               example-1/lens.md
                               example-1/curves/distortion.csv
   ```

2. Write `source.md` and, if copying is allowed, `text.md` and `figures/`. US patents may be copied,
   papers only with a license such as CC BY. Never store a PDF, only its address and hash.
3. Write `lens.md` from the source, not from memory. A good example is
   [US9128273B2/example-1](designs/US/9128/US9128273B2/example-1/lens.md).
4. Add the lens to the list at the end of `source.md`.
5. Add or update the line in `catalog/examined.csv`.
6. Let someone else, or an AI that has not seen your work, compare the file with the source, and add the result
   to `catalog/checked.csv`: `ok`, `corrected` or `unclear`. Do this for lenses that a program read as well.
   The mistakes found so far were mostly the stop, field, F-number and image height, aspheric terms that
   stand on a second line or under blank cells of a table, a conic constant given as 1 + K, and object distances.
7. Run the checks below.

## 4. Many patents, by program

`tools/patent_reader/` finds US patents, reads their lens tables and tests them. It needs numpy.

```
python tools/patent_reader/download.py     # texts of patents granted since the last search
python tools/patent_reader/read.py         # reads the ones that are not in examined.csv
python tools/import_patents.py             # writes designs/ and catalog/examined.csv
```

Nothing in the repository changes before the last step. Everything until then is in `downloads/`, which
git ignores.

- The program's own search covers granted US patents in CPC classes G02B 9, 13 and 15 with the words "focal
  length" and "abbe". `download.py --query` can search for something else, such as mirror systems in
  G02B 17. Patents in `examined.csv` are skipped in any case.
- A lens is accepted if the printed focal length follows from its table at every position, at least one
  other printed number agrees, and real rays focus at the image plane.
- The program only reads centered lenses with spheres and aspheres in powers of r. When it learns a new
  surface, download the candidates again with `download.py --again zernike` and give `read.py` their
  names. The words are those of the column `special_features`.
- If a lens passes and is still wrong, add it to `tools/patent_reader/excluded.csv` with the reason.
- The search uses ppubs.uspto.gov, which will need a login from 2027-01-08. `uspto.py` has to be changed
  then. Google Patents does not allow programs.
- `raytrace.py` in the same folder is a small ray tracer that shares no code with any package. Use it to
  decide who is right when a package and a patent differ.

Patents from other countries need their own reader. Their folders follow the same pattern, `text.md`
keeps the original language, and `lens.md` is in English.

## 5. Checks

```
python tools/check_format.py          # format, also writes catalog/designs.csv
python tools/check_first_order.py     # focal lengths of the lenses that a program read
python tools/find_duplicates.py       # is a lens in the repository twice?
python tools/update_readme.py         # the numbers in the README
python tools/update_prescriptions.py  # the numbers in PRESCRIPTIONS.md
```

`find_duplicates.py` compares the shape of the lenses and not their names, so it finds the same lens in
two patents of a family, in patents of two countries, at another scale or drawn from the other side. For
each pair it reports, decide and add a line to `catalog/same_lenses.csv`:

- `left out`: it is the same lens. Keep the better one: more printed results, a sharper focus, no
  doubtful values. Delete the other folder. The importer will not write it again.
- `kept`: both stay, because a real difference is the point, such as other air spaces.

Two versions of one lens with *different aspheric terms* mean that one of them was misprinted or misread.
The one that focuses more sharply is right.

## 6. Results of the packages

The lenses have models for Optiland 0.7.1 and RayOptics 0.9.12, except those with XY and Forbes surfaces that were
added last. A new lens does not need them.
[benchmarks/INSTRUCTIONS.md](benchmarks/INSTRUCTIONS.md) says how to write and run them.
