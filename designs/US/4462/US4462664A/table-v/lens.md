# Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1

- lens: US4462664A/table-v
- source: US4462664A
- example: Table V in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.5 to 195
- f_number: 2.95 to 4.1
- half_field_deg: 22.8 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 51.5 to 195 mm at f/2.95 to 4.1, with a half field of 22.8 to 6.3
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.0385 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.95 | 22.8 | 2.883 | 50.035 | 5.006 | 38.86895 |
| 2 | 85 | 3.5 | not given | 14.285 | 31.496 | 2.782 | 48.37363 |
| 3 | 135 | 3.7 | not given | 23.334 | 15.039 | 0.994 | 57.80664 |
| 4 | 195 | 4.1 | 6.3 | 28.899 | 1 | 0.5 | 67.12623 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.687 | 7.471 | 1.487 / 70.4 | element 1 |
| 2 | -198.419 | 0.2 | air |  |
| 3 | 95.447 | 7.353 | 1.487 / 70.4 | element 2 |
| 4 | -139.52 | 2 | 1.805 / 25.5 | element 3 |
| 5 | -5325.16 | d5 | air |  |
| 6 | -190.88 | 1.5 | 1.773 / 49.7 | element 4 |
| 7 | 48.001 | 5.742 | air |  |
| 8 | -58.215 | 2 | 1.697 / 55.5 | element 5 |
| 9 | 42.255 | 4.992 | 1.847 / 23.8 | element 6 |
| 10 | 2180.742 | d10 | air |  |
| 11 | 154.385 | 3.104 | 1.847 / 23.8 | element 7 |
| 12 | -536.964 | 0.2 | air |  |
| 13 | 34.221 | 8.851 | 1.487 / 70.4 | element 8 |
| 14 | -42.312 | 1.5 | 1.805 / 25.5 | element 9 |
| 15 | 124.66 | d15 | air |  |
| 16 | 27.114 | 5.691 | 1.581 / 40.9 | element 10 |
| 17 | 167.817 | 6.077 | air |  |
| 18 | 35.204 | 1.5 | 1.847 / 23.8 | element 11 |
| 19 | 22.92 | 1.62 | air |  |
| 20 | 36.325 | 6.578 | 1.541 / 47.2 | element 12 |
| 21 | -83.5 | 8.928 | air |  |
| 22 | -18.143 | 1.5 | 1.834 / 37.3 | element 13 |
| 23 | 114.343 | 0.617 | air |  |
| 24 | 278.786 | 3.152 | 1.847 / 23.8 | element 14 |
| 25 | -35.211 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table V in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table V in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table V in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.7, 85.4, 135.9, 197.0 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.552
  mm, belongs to the first position; the numbers give 38.87.
- The table was read by an AI from the text of the patent and traced before it was taken.
