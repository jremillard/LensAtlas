# Camera lens, 3 elements, 0.394 mm, f/2.5

- lens: US2720814A/example-1
- source: US2720814A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.394
- f_number: 2.5
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Cooke type triplet optical objective". It has 3 elements with
spherical surfaces only. The focal length is 0.394 mm at f/2.5, with a half field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.242 | 0.074 | 1.617 / 55 | element 1 |
| 2 | -0.67 | 0.0415 | air |  |
| 3 | -0.21 | 0.025 | 1.649 / 33.8 | element 2 |
| 4 | 0.1495 | 0.0132 | air |  |
| 5 | 0.325 | 0.144 | 1.651 / 55.8 | element 3 |
| 6 | -0.1682 | 0.3176 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.394 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02720814-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.144 here, 0.142465 there.
