# Camera lens, 5 elements, 100 mm, f/1.4

- lens: US2777363A/example-1
- source: US2777363A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective comprising two collective and two dispersive
members enclosing a diaphragm". It has 5 elements with spherical surfaces only. The focal length is
100 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 12.82 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.672 | 12.737 | 1.61995 / 60.5 | element 1 |
| 2 | 324.885 | 0.291 | air |  |
| 3 | 46.086 | 18.633 | 1.6045 / 60.5 | element 2 |
| 4 | 29.135 | 20.816 | air |  |
| 5 | -46.304 | 4.075 | 1.6722 / 32.2 | element 3 |
| 6 | 46.304 | 32.097 | 1.6642 / 56.2 | element 4 |
| 7 | -64.668 | 0.727 | air |  |
| 8 | 98.579 | 22.854 | 1.61995 / 60.5 | element 5 |
| 9 | -139.126 | 64.3359 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02777363-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.74. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.74). A number in
  the table or the printed value may be misprinted, or it is rounded differently.
