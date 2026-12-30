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
3. **System**: object, stop, aperture, field, wavelengths, image plane, one line for each. If the source
   leaves something out, the line says so and says what to use instead. See "Lines of the System section".
4. **Prescription**: tables. The first has surface, radius, thickness, material and remarks.
   "Thickness" is the distance to the next surface. If the object distance or a space changes, the
   System section has a table with one row per position. A curved image surface is given in the System
   section too. Special surfaces have tables of their own, see below.
5. **Expected results**: see below.
6. **Printed but not compared**: other numbers and plots of the source, and why they are not used.
7. **Notes**: doubts and mistakes in the source, and choices that were made. Optional.

### Lines of the System section

A program and a person both have to understand these lines, so each case has one wording. The line starts with one
of the forms below, and more sentences can follow. `tools/section_format.py` has the full list, and
`check_format.py` rejects every other wording. If a new lens needs a new form, add it there and here. N stands for
a number, which is always in mm, degrees or um.

There is one line for the object, one for the stop, one for the aperture, one for the field and one for the image.

**When the source does not say it**

| words | meaning |
|---|---|
| not given | The source does not have it. The tables and the text were searched, and the pages with the drawings and plots were looked at. |
| not given in the text | Neither the tables nor the text have it. The drawings and plots were not looked at and may show it. |
| not given in the lens table | The table does not have it. The text was not searched. |
| not read here | Nobody has looked for it yet. The source may have it. |

The line then says what to use, for example "Use surface 1. No expected value depends on it." Such a number is a
choice of LensAtlas and not a value of the source. Never put an estimate there without saying so. If the source says
something that gives no number for this lens, such as a stop that is only drawn or the field of a whole family of
lenses, the notes say it, in an item that starts with `Stop:`, `Aperture:` or `Field:`. Such an item also says where
a value comes from, if it was read from a plot or calculated.

If a number was calculated from other printed ones, for example an image height from a field number and a
magnification, the Notes say so with an item that starts with `Field:`, `Aperture:` or `Stop:`.

**Object**

- `Object at infinity.`
- `Object at a distance of N from surface 1.` If it lies in a material: `, in a medium BK7.`
- `The object distance from surface 1 changes: see the table.` The column is `object distance`.
- `Object: …` for a display that touches the lens and similar cases.

**Stop**

- `Stop: surface 5.` The stop is a row of the table. If the source prints its size: `Stop: surface 5, diameter N.`
- `Stop: N behind surface 5, as printed in the patent.` The stop is not a row of the table but lies in the space
  behind surface 5, at this distance from the vertex of surface 5. If the distance comes from somewhere else, the line
  says that instead: `from the Zemax file` (of the LensLibrary or of lens-designs.com), `the middle of the space`, when
  the source only says that the stop is about there, or `calculated`, when it follows from something else that the source
  says, such as a telecentric image side. The notes say how. The distance can be longer than the space, if the stop
  lies inside the hollow of the next surface.
- `Stop: behind surface 5, at the distance s5 in the table, as printed in the patent.` The same, if the distance is
  different at each position. `s5` is a column after `d5`. It is the part of d5 in front of the stop.
- `Stop: N in front of surface 1.` The stop is in front of the lens. A negative number means that it is behind the
  vertex of surface 1.
- `Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.`
- `Stop: not given. Use surface 1. No expected value depends on it.`, or `not read here`.
- `Stop in x: surface 11, …` and `Stop in y: surface 2, …`, if there are two.

**Aperture**

- `Entrance pupil diameter: focal length divided by F-number.` Both are in the header or, for a zoom lens, in the table.
- `Entrance pupil diameter: 2 × focal length × numerical aperture = N.`
- `Entrance pupil diameter N.`
- `F-number N (focal length divided by entrance pupil diameter).`
- `Numerical aperture at the object N.`
- `Aperture: numerical aperture at the specimen, see the table.` The column is `numerical aperture`.
- `Aperture: see the table.` The column is `F-number`, `entrance pupil diameter` or `stop diameter`.
- `Aperture: an entrance pupil diameter of N at the strongest magnification.` For zoom microscopes.
- `Aperture: N mm diameter at the stop.`
- `F-number: not given in the lens table. No expected value depends on it. Use F/20 for drawings.` The same with
  `Aperture:`, with `not given` or `not read here`, and with `Use an entrance pupil of N mm for drawings.`
- No line, if the line of the stop has its diameter and nothing else is known.

**Field**

- `Half field: N degrees.`, `Half field: see the table.` or `Half field: N degrees at the weakest magnification.`
- `Field: image heights up to N.` or `Field: object heights up to N.` They are measured from the axis.
- `Fields, field angle in deg, in y: 0, 14, 20.` In the same way `object height in mm` and `real image height in mm`.
- `Fields, field angle in deg as (x, y): (0, 0), (5, 10).`, for lenses that are not symmetric.
- `Field: not given.`, `Field: not given in the lens table.` or `Field: not read here.`

**Image**

- `Image plane at the printed distance, the last thickness.`
- `Image plane: the patent does not print its distance. The last thickness is the paraxial focus.`
- `Image: surface 12, plane.` The image is a row of the table. For a curved one: `Image: surface 12, sphere with the
  radius N.`
- `Specimen at the printed distance, the last thickness.`, for microscope objectives that are traced backwards.
- `Image plane: none, the light leaves parallel.` or `No image: …`

**Other lines**

- `Wavelengths: 0.4861, 0.5876 um. The main one is 0.5876 um.`, if the lens is used at more than the one of the header.
- `Rays are aimed at the stop, …`, `Vignetting factors as in Zemax …`, `The middle of the light cone at the object is …`,
  `Obscuration: …` and the few others that the script knows.

After the lines comes the table of the positions, if there are several. Its first column is `position`. The columns `d5`,
`d12` and so on are the thicknesses of the surfaces 5 and 12.

### Prescription tables

The rows are numbered 1, 2, 3 without gaps, and the image, if it is a row, is the last one. A thickness is a number,
`infinity`, or the name of a column in the table of positions. A material is `air`, `mirror`, index / Abbe number, an
index alone, the name of a glass or `gradient 1`. The optional column `semi-diameter` is before the remarks. A
table that starts with `material` has the index of each material at several wavelengths.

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
- **Gradient index along the axis**: if the index changes with z, alone or together with r, the table has the columns
  `gradient`, `wavelength (um)`, `term` and `value`, with one row per term. The term `N20` is the coefficient of
  r² z⁰, `N01` the one of r⁰ z¹: n(r, z) = sum of N_ij r^i z^j. N00 is the index at r = 0, z = 0. z is measured from
  the vertex of the surface where the glass begins, positive to the right. A power above 9 needs a comma: `N10,0`.
  A term that is missing is 0. A gradient that only changes with r keeps the table above.
- **Spherical gradient index**: the index is the same on spheres around one point of the axis. The table has the
  columns `gradient`, `wavelength (um)`, `center`, `N0`, `N1`, `N2` and so on. `center` is the z of that point, measured
  like z above. n(s) = N0 + N1 s + N2 s² + …, where s is how far the sphere through the point lies from the vertex
  along the axis: s = z on the axis, and s = center − d for a center to the right, s = center + d for one to the left (center is negative there),
  with d the distance from the center. If the patent counts from the center instead, the columns are `D0`, `D1`,
  `D2` and so on: n(d) = D0 + D1 d + D2 d² + ….
- **XY polynomials and Zernike terms**: one row for each term and one column for each surface: `term`, `surface 13`,
  `surface 14`. The first rows are `K` and, if there is one, `r_norm`. The terms are `x^2 y^1` or, for Zernike, `Z5`.
  Zernike tables also have a row `order` with `noll`, `fringe` or `codev` (the numbering of the program Code V), because the numbering differs. An empty cell means that
  the surface does not have the term.
- A surface can be in the table of the aspheres and in the one for XY terms. Then both are added, and K is only in the
  first.
- **Diffractive surfaces**: one row for each surface with `C2`, `C4` and so on, the coefficients of r², r⁴ and so on in
  the optical path that the surface adds. The Conventions give the formula, the unit and the design wavelength. If the
  lines run along x, the coefficients are `C1`, `C2`, `C3` for y, y² and y³.
- **Gratings with equal lines**: the type is `grating`, and the remarks have `400 lines/mm, order 1`.
- **Ideal lenses**: the type is `ideal lens`, and the remarks have `focal length 100`.
- **Mirrors, tilts and freeform surfaces**: the first table has a column `type` after `surface` and a last row for the
  image. Tilts and shifts are rows of the type `coordinate break` and have a table of their own. If the light passes a
  face more than once, the face has a row for each pass.

- **Fresnel lenses**: a row with the radius (and aspheric terms) of the curve that gives the slopes, and "Fresnel surface" in
  the remarks. The surface itself is flat: light meets it at the vertex plane and is bent as if it had the slope of the
  curve at that height. The notes say so too.
- **Anamorphic aspheres**: the radius cell says both radii like for a toroid. One row for each surface with `Kx`, `Ky`,
  `AR`, `BR`, `CR`, `DR` for the size of the terms and `AP`, `BP`, `CP`, `DP` for how much they differ in x and y.
- **Biconics**: the radius cell says both radii like for a toroid. XY terms are in the table of the XY terms. If the two
  directions have conic constants of their own, the rows `Kx` and `Ky` take the place of `K`. The Conventions give the
  formula.
- **Toroids**: the radius cell says both radii, `y: -12.5, x: infinity`. Aspheric terms in y are in the table of the
  aspheres. The Conventions say about which axis the curve is turned.
- **Toroids whose second radius changes along the lens** (laser scanning lenses): a table of its own with `D2`, `D4` and
  so on (or `B1`, `B2`, the name in the patent), or `D2s` and `D2e` if the two halves differ. If the aspheric terms along the lens differ too, a second table has
  `A4e` and so on for the half e. The Conventions give the formula.
- **Twisted toroids**: the row type is `twisted toroid` and the radius cell says both radii like for a toroid. A cross
  curve is moved along a main curve; its radius and its tilt change on the way. The table has the columns `term`,
  `surface 5` and so on. The first row, `main curve`, says `x` or `y`. The other rows have the names of the patent. The
  Conventions give the formula.
- **Off-axis conics**: the table of XY terms starts with the rows `a`, `b` and `t (deg)` instead of `K`.
- **Superconics and splines**: a table of their own with one column for each surface. The Conventions give the formula.
- **Zoom positions of folded lenses**: the table of the positions can also have columns for the place, the shift or the
  tilt of a surface, for the diameter of the stop, and for values of the whole lens such as `focal length`.
  For a mirror that changes its shape, the table of the XY terms has the name of a column, such as `C4`, in place of a
  number.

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
