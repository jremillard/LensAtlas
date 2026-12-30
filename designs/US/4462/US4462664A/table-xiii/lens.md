# Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1

- lens: US4462664A/table-xiii
- source: US4462664A
- example: Table XIII in text.md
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
- Stop: 4.098 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.95 | 22.8 | 1.774 | 47.246 | 8.989 | 38.86716 |
| 2 | 85 | 3.5 | not given | 12.804 | 30.473 | 4.084 | 49.6851 |
| 3 | 135 | 3.7 | not given | 23.69 | 15.272 | 2.537 | 55.76557 |
| 4 | 195 | 4.1 | 6.3 | 28.07 | 2 | 0.5 | 67.10448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 2 | 1.847 / 23.8 | element 1 |
| 2 | 61.777 | 8.54 | 1.487 / 70.4 | element 2 |
| 3 | -139.015 | 0.2 | air |  |
| 4 | 57.007 | 4.333 | 1.487 / 70.4 | element 3 |
| 5 | 141.831 | d5 | air |  |
| 6 | -219.606 | 1.5 | 1.773 / 49.7 | element 4 |
| 7 | 42.712 | 4.608 | air |  |
| 8 | -50.056 | 2 | 1.697 / 55.5 | element 5 |
| 9 | 39.784 | 4.992 | 1.847 / 23.8 | element 6 |
| 10 | -1453.3 | d10 | air |  |
| 11 | 93.289 | 3.836 | 1.805 / 25.5 | element 7 |
| 12 | -218.835 | 0.2 | air |  |
| 13 | 37.17 | 7.645 | 1.487 / 70.4 | element 8 |
| 14 | -60.263 | 1.5 | 1.847 / 23.8 | element 9 |
| 15 | 74.16 | d15 | air |  |
| 16 | 28.233 | 5.691 | 1.583 / 45.7 | element 10 |
| 17 | 161.805 | 8.196 | air |  |
| 18 | 41.946 | 1.5 | 1.847 / 23.8 | element 11 |
| 19 | 23.983 | 1.133 | air |  |
| 20 | 33.166 | 4.571 | 1.532 / 48.8 | element 12 |
| 21 | -115.744 | 11 | air |  |
| 22 | -18.977 | 1.5 | 1.834 / 37.3 | element 13 |
| 23 | 73.633 | 0.505 | air |  |
| 24 | 94.636 | 5.041 | 1.785 / 25.7 | element 14 |
| 25 | -31.88 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 1.8 | printed | Table XIII in text.md |
| f_2 | focal length | position 2 | 85 | mm | 2.98 | printed | Table XIII in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.73 | printed | Table XIII in text.md |
| f_4 | focal length | position 4 | 195 | mm | 6.83 | printed | Table XIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 51.7, 85.3, 135.8, 197.0 mm where the patent prints 51.5, 85, 135,
  195. All lenses of this patent come out about 1 % too long, and all group focal lengths of table
  XXVIII behind the stop too, so the printed values are for another colour or rounded, and not a
  sign of a misprint. The tolerance is wide for this reason. The printed back focal length, 38.55
  mm, belongs to the first position; the numbers give 38.87.
- The table was read by an AI from the text of the patent and traced before it was taken.
