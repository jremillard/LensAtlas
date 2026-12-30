# Zoom lens, 19 elements, 158.88 to 600 mm, f/5.89 to 9.18

- lens: US12742953B2/example-3
- source: US12742953B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 158.88 to 600
- f_number: 5.89 to 9.18
- half_field_deg: 7.75 to 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements with spherical surfaces only. The focal length is 158.88 to 600 mm at f/5.89 to 9.18,
with a half field of 7.75 to 2.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d33 |
|---|---|---|---|---|---|---|
| 1 | 158.88 | 5.89 | 7.75 | 37.49 | 55.5 | 38.497207 |
| 2 | not given | 7.47 | 4.13 | 93.34 | 29.4 | 69.493905 |
| 3 | 600 | 9.18 | 2.07 | 152.29 | 2 | 91.995283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.499 | 6.41 | 1.48749 / 70.2 | element 1 |
| 2 | -682.613 | 39.2 | air |  |
| 3 | 383.309 | 6.65 | 1.497 / 81.5 | element 2 |
| 4 | -198.255 | 2 | 1.6134 / 44.3 | element 3 |
| 5 | 606.142 | d5 | air |  |
| 6 | 348.709 | 2.47 | 1.72322 / 28.3 | element 4 |
| 7 | -138.862 | 0 | air |  |
| 8 | -138.862 | 1.5 | 1.7832 / 48.3 | element 5 |
| 9 | -529.645 | 1.77 | air |  |
| 10 | 342.121 | 1 | 1.83481 / 42.7 | element 6 |
| 11 | 86.145 | 3.07 | air |  |
| 12 | -77.314 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 76.558 | 2.92 | 1.83899 / 33.6 | element 8 |
| 14 | -2475.163 | d14 | air |  |
| 15 | 45.295 | 8.27 | 1.497 / 81.5 | element 9 |
| 16 | -85.968 | 0.55 | air |  |
| 17 | 187.609 | 1.35 | 1.7725 / 49.6 | element 10 |
| 18 | 25.519 | 6.17 | 1.54072 / 47.2 | element 11 |
| 19 | 244.166 | 0.45 | air |  |
| 20 | 67.987 | 7.13 | 1.51823 / 58.9 | element 12 |
| 21 | -31.867 | 1.3 | 1.7725 / 49.6 | element 13 |
| 22 | 786.113 | 20.13 | air |  |
| 23 | infinity | 18.06 | air | stop |
| 24 | 144.798 | 1.3 | 2.00069 / 25.5 | element 14 |
| 25 | 51.669 | 5.42 | 1.6134 / 44.3 | element 15 |
| 26 | -55.655 | 17.46 | air |  |
| 27 | -69.421 | 2.01 | 1.51742 / 52.4 | element 16 |
| 28 | -39.772 | 10 | air |  |
| 29 | -35.157 | 0.9 | 1.59522 / 67.7 | element 17 |
| 30 | -1176.924 | 26.96 | air |  |
| 31 | -38.517 | 1.3 | 1.497 / 81.5 | element 18 |
| 32 | 48.58 | 3.66 | 1.72047 / 34.7 | element 19 |
| 33 | -489.785 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 158.88 | mm | 0.636 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Position 2: the patent prints a focal length of 299.63 mm and an image distance of 64.61 mm. The
  printed spaces give 312.6 and 69.49 mm. All groups and the two end positions agree with the
  patent, so the spaces of this position are misprinted.
