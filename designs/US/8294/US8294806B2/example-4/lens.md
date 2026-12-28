# Camera lens, 16 elements, 65.032 mm, f/2.93

- lens: US8294806B2/example-4
- source: US8294806B2
- example: Example 4 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.032
- f_number: 2.93
- half_field_deg: 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens system and image pickup
apparatus". It has 16 elements with spherical surfaces only. The focal length is 65.032 mm at
f/2.93, with a half field of 18.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.92828 | 1.448 | 1.658441 / 50.88 | element 1 |
| 2 | 29.04973 | 6.39608 | air |  |
| 3 | 158.6984 | 3.38717 | 1.834807 / 42.72 | element 2 |
| 4 | -110.496 | 0.39938 | air |  |
| 5 | 41.06505 | 0.74615 | 1.84666 / 23.93 | element 3 |
| 6 | 23.93291 | 6.30882 | 1.729157 / 54.68 | element 4 |
| 7 | -105.44 | 1.0025 | air |  |
| 8 | -162.689 | 0.74643 | 1.720467 / 34.7 | element 5 |
| 9 | 29.18622 | 2.27565 | 1.84666 / 23.93 | element 6 |
| 10 | 89.8985 | 1.19787 | air |  |
| 11 | -467.99 | 1 | 1.846657 / 23.89 | element 7 |
| 12 | -2296.77 | 1.19787 | air |  |
| 13 | -467.437 | 1.27591 | 1.785896 / 44.2 | element 8 |
| 14 | 35.89623 | 3.59294 | air |  |
| 15 | -29.8814 | 1.10898 | 1.647689 / 33.79 | element 9 |
| 16 | 35.55189 | 5.85598 | 1.850259 / 32.29 | element 10 |
| 17 | -32.0667 | 14.84685 | air |  |
| 18 | infinity | 25.01997 | air | stop |
| 19 | 91.40787 | 4.17404 | 1.651597 / 58.55 | element 11 |
| 20 | -57.3316 | 0.0684 | air |  |
| 21 | 72.75638 | 5.63614 | 1.638539 / 55.38 | element 12 |
| 22 | -38.5522 | 1.65564 | 1.84666 / 23.93 | element 13 |
| 23 | -1261.48 | 1.619254 | air |  |
| 24 | -1024.21 | 1.0823 | 1.729157 / 54.68 | element 14 |
| 25 | 23.08474 | 2.97613 | 1.755199 / 27.51 | element 15 |
| 26 | 29.26141 | 2.44215 | air |  |
| 27 | 31.51304 | 4.30005 | 1.583126 / 59.4 | element 16 |
| 28 | 91.08727 | 40.7201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.032 | mm | 0.26 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08294806-4.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 64.593. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 64.5928). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
