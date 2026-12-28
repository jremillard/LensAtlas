# Zoom lens, 10 elements, 230 mm, f/6.3

- lens: US2663223A/example-1
- source: US2663223A
- example: Example 1 (the only one), page 6 of the PDF
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 230
- f_number: 6.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens from the patent "Variable magnification optical system". It has 10 elements with
spherical surfaces only. The focal length is 230 mm at f/6.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.7 | 7.85 | 1.623 / 36 | element 1 |
| 2 | 80.29 | 28 | 1.572 / 57.7 | element 2 |
| 3 | infinity | 112.75 | air |  |
| 4 | 357 | 5.14 | 1.572 / 57.7 | element 3 |
| 5 | 40.64 | 14.19 | 1.623 / 39.6 | element 4 |
| 6 | 77.84 | 27.46 | air |  |
| 7 | -77.84 | 14.19 | 1.623 / 39.6 | element 5 |
| 8 | -40.64 | 5.14 | 1.572 / 57.7 | element 6 |
| 9 | -357 | 112.75 | air | stop |
| 10 | infinity | 28 | 1.572 / 57.7 | element 7 |
| 11 | -80.29 | 7.85 | 1.623 / 36 | element 8 |
| 12 | -182.7 | 2.5 | air |  |
| 13 | 142.1 | 34.5 | 1.517 / 60.6 | element 9 |
| 14 | -99.4 | 7.37 | 1.7 / 30.3 | element 10 |
| 15 | -261.2 | 207.4672 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 230 | mm | 0.92 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02663223.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 227.97. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 14: 1.7 here, 1.7 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 227.97). A number in
  the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
