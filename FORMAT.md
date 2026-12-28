# Format of the design files

Everything about a lens is in one text file, `lens.md`, written in English for people and for AI
assistants. It has to be complete: someone who has only this file must be able to build the lens in
any optics package and check it. `python tools/check_format.py` checks the parts that a script can
check and rewrites `catalog/designs.csv`.

## Folders

```
designs/US/9128/US9128273B2/        a source: here a US patent
    source.md                       where it comes from, dates, links, rights
    text.md                         its text, if the license allows a copy
    figures/                        the drawings and plots that matter, if allowed
    example-1/                      one lens of this source
        lens.md
        curves/                     curves read from plots, as CSV
designs/papers/2023/10.3390_mi15010064/
designs/collections/LensLibrary/        designs that are only known through a collection
```

- Patents: country code, then the number without its last three digits, then the full publication
  number with country and kind code. Other countries work the same way: `designs/JP/…`,
  `designs/CN/…`, `designs/EP/…`.
- Papers: the year, then the DOI with `/` replaced by `_`.
- Lens folders are named after the source: `example-1`, `embodiment-2`, `table-3`.
- A source in another language keeps its original text in `text.md`. The `lens.md` is always in
  English.
- PDFs are never stored, only their address and hash. Text and figures are stored only if they are
  free to copy, such as patents and CC BY papers. For anything else, `source.md` has the link, and
  `lens.md` has the numbers.

## source.md

A title, then a list of `- key: value` lines. Needed: `source`, `kind` (patent or paper), `published`,
`language`, `text`, `rights`. Patents also have `country`, `number`, `inventor`, `owner` and, if
known, `filed`. Links, figures and a list of the lenses follow.

If values come from a video, a section Video has its link, title, channel and upload date, the program and
version it shows, the time of every value and the day it was read. The video itself is not copied.

## lens.md

### Header

A title, then a list of `- key: value` lines.

| key | meaning |
|---|---|
| lens | source folder and lens folder |
| source | the same as in source.md |
| example | which example, table and figure of the source |
| type | what kind of lens it is |
| elements | number of lenses and mirrors |
| surfaces | kinds of surfaces: sphere, even asphere, cylinder, diffractive, mirror and so on |
| materials | model glass, catalog glass, gradient index and so on |
| configurations | number of zoom or focus positions |
| object | infinity or finite |
| wavelength_um | wavelengths |
| reading | who took the numbers from the source: `program`, `AI` or `person`. `LensLibrary` means a Zemax file of that library |

Most lenses have `reading: program`. `tools/import_patents.py` read them from patent tables. It accepts
a table only if the printed focal length and at least one other printed number follow from it.
Afterwards a second AI compared every lens with the text of its patent and corrected about half of the files, most
often the field, the F-number, the stop, missing aspheric terms or the image height. So a new run of the import program
does not give the present files. No person has read them. Their descriptions are made from the data,
plots are not used, and the PDF is linked but has no hash.
`python tools/check_first_order.py` recalculates their focal lengths from the tables.

`catalog/checked.csv` lists every lens with the result of the second check: `ok`, `corrected` (with what was
wrong) or `unclear` (the source contradicts itself or could not be compared), and a remark.
Add a line for every new lens, after someone other than the author of the file has compared it with the source.

The type of a lens that a program read follows from its numbers: `infrared lens` (indices given
for a wavelength above 0.78 um), `zoom lens` (focal
length changes by more than 2%), `wide-angle lens` (half field of 45 degrees or more), `telephoto lens`
(half field below 12 degrees), `miniature camera lens` (focal length below 10 mm and at least half of the
surfaces aspheric) and `camera lens` for the rest. `tools/update_readme.py` groups the types for the
README, so use a type from its list if one fits.

If they apply: `focal_length_mm`, `f_number`, `half_field_deg`, `magnification`,
`numerical_aperture`, `object_field_mm`.

### Sections, in this order

1. **Description**: what the lens is, in plain words, and what makes it a good test.
2. **Conventions**: units, signs, the formula of every special surface.
3. **System**: object, stop, aperture, field, wavelengths, image plane. If the source leaves
   something out, this says so and says what to use instead.
4. **Prescription**: tables. The first has surface, radius, thickness, material and remarks.
   "Thickness" is the distance to the next surface. If the object distance or a space changes, the
   System section has a table with one row per position. A curved image surface is given in the System
   section too. Special surfaces have tables of their own, see below.
5. **Expected results**: see below.
6. **Printed but not compared**: other numbers and plots of the source, and why they are not used.
7. **Notes**: doubts and mistakes in the source, and choices that were made. Optional.

### Tables of special surfaces

The Conventions of the file give the formula. All these terms are added to the conic with `radius` and `K`. Coefficients
keep all printed digits.

- **Aspheres**: one row for each surface, with the columns `surface`, `K`, `A4`, `A6` and so on.
- **Forbes Qcon**: one row for each surface, with `surface`, `K`, `r_norm`, `Q0`, `Q1` and so on. `r_norm` is the
  normalization radius. Q0 belongs to the 4th order, Q1 to the 6th: many patents name them that way. Without a printed
  normalization radius the surface is not defined.
- **Forbes Qbfs**: the same with `Qbfs0`, `Qbfs1` and so on, and without `K`. The radius is the one of the best-fit
  sphere.
- **Gradient index**: the material of the surface is `gradient`, or `gradient 1`, `gradient 2` if there are several. A
  table has the columns `gradient`, `wavelength (um)`, `N0`, `N1`, `N2` and so on, with one row per wavelength.
  n(r) = N0 + N1 r² + N2 r⁴ + …, with r the distance from the axis. A stop inside such a lens splits it into two
  surfaces with the same gradient.
- **XY polynomials and Zernike terms**: one row for each term and one column for each surface: `term`, `surface 13`,
  `surface 14`. The first rows are `K` and, if there is one, `r_norm`. The terms are `x^2 y^1` or, for Zernike, `Z5`.
  Zernike tables also have a row `order` with `noll`, `fringe` or `codev` (the numbering of the program Code V), because the numbering differs. An empty cell means that
  the surface does not have the term.
- A surface can be in the table of the aspheres and in the one for XY terms. Then both are added, and K is only in the
  first.
- **Mirrors, tilts and freeform surfaces**: the first table has a column `type` after `surface` and a last row for the
  image. Tilts and shifts are rows of the type `coordinate break` and have a table of their own. If the light passes a
  face more than once, the face has a row for each pass.

- **Anamorphic aspheres**: the radius cell says both radii like for a toroid. One row for each surface with `Kx`, `Ky`,
  `AR`, `BR`, `CR`, `DR` for the size of the terms and `AP`, `BP`, `CP`, `DP` for how much they differ in x and y.
- **Biconics**: the radius cell says both radii like for a toroid. XY terms are in the table of the XY terms. If the two
  directions have conic constants of their own, the rows `Kx` and `Ky` take the place of `K`. The Conventions give the
  formula.
- **Toroids**: the radius cell says both radii, `y: -12.5, x: infinity`. Aspheric terms in y are in the table of the
  aspheres. The Conventions say about which axis the curve is turned.
- **Off-axis conics**: the table of XY terms starts with the rows `a`, `b` and `t (deg)` instead of `K`.
- **Superconics and splines**: a table of their own with one column for each surface. The Conventions give the formula.
- **Zoom positions of folded lenses**: the table of the positions can also have columns for the place, the shift or the
  tilt of a surface, for the diameter of the stop, and for values of the whole lens such as `focal length`.

### Expected results

One table with every number that a simulation should reproduce.

| column | meaning |
|---|---|
| id | short name, used by the models |
| quantity | what it is, exact enough to calculate it |
| conditions | field, wavelength, zoom position |
| value, unit, tolerance | the value of the source and the largest difference that counts as a match |
| evidence | `printed` for a number in the text or a table, `plot` for a value read from a curve, `zemax` for a value from a Zemax report of the LensLibrary, or from a Zemax screen in a video that the notes link to |
| where | where the source has it |

The tolerance is set before any package is run:

| quantity | tolerance |
|---|---|
| focal length and back focus of the system | 0.4%, or half of the last printed digit if that is more (zeros at the end do not count as printed digits) |
| focal length of a single element or group | 0.8% |
| image height | 2% |
| Strehl ratio | 0.015 |
| values from plots | what the plot can be read to, stated for each |
| values from Zemax reports | 0.1% for paraxial values, 1% for ray heights |
| other | what the printed digits allow |

Unless the row or the notes say otherwise:

- Distortion compares the height of the chief ray with that of a very small field angle, scaled by the
  tangent of the angle (or by the object height), in the same image plane.
- The half field is the angle of the chief ray in object space, also for a close object. Packages often
  place a close object point with the paraxial entrance pupil, and then the real chief ray has another angle.
- Materials are the index at the d line and the Abbe number, unless the Conventions name another line
  or wavelength.
- Distances such as the back focus are geometric: plates between lens and image count with their thickness.
- RMS spot sizes and energy circles are about the centroid of the rays. Rays fill the pupil evenly.
- Strehl ratio and wavefront error are for the given image plane, with piston and tilt removed.

A tolerance is never changed because a package misses it. If a first run shows that the source was
misread, the definition can be corrected, but the notes must say so.

A printed value stays in the table even if it seems to be wrong. The notes then name it as doubtful
and say why.
