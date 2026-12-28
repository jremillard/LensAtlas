# Camera lens, 3 elements, 100 mm, f/3

- lens: US2645157A/example-1
- source: US2645157A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective of the triplet type". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/3, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 5.9 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5 | 6 | 1.638 / 55.5 | element 1 |
| 2 | -942.7 | 9.2 | air |  |
| 3 | -50.5 | 2 | 1.648 / 33.8 | element 2 |
| 4 | 41.7 | 9.9 | air |  |
| 5 | 243.5 | 6 | 1.638 / 55.5 | element 3 |
| 6 | -39.4 | 84.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 84.3 | mm | 0.337 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02645157-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 98.715. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 98.7148). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
