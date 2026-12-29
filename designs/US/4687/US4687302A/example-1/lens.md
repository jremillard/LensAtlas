# Zoom lens, 14 elements, 100 to 282.4 mm, f/4

- lens: US4687302A/example-1
- source: US4687302A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 282.4
- f_number: 4
- half_field_deg: 36.15 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 100 to 282.4 mm at f/4, with a half field of 36.15 to 14.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.125 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.15 | 157.1584 | 4.463 | 1.6896 | 121.081506 |
| 2 | 192.6 | 4 | not given | 42.28 | 28.4556 | 48.2642 | 121.094076 |
| 3 | 282.4 | 4 | 14.5 | 2.6409 | 50.7707 | 91.5814 | 121.112216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 514.92 | 16.88 | 1.60311 / 60.7 | element 1 |
| 2 | -19390.45 | 0.56 | air |  |
| 3 | 272.87 | 7.17 | 1.804 / 46.6 | element 2 |
| 4 | 80.69 | 33.01 | air |  |
| 5 | 1189.57 | 17.25 | 1.63636 / 35.4 | element 3 |
| 6 | -224.96 | 2.9 | air |  |
| 7 | -201.8 | 5.24 | 1.816 / 46.6 | element 4 |
| 8 | 345.64 | 4.61 | air |  |
| 9 | 133.81 | 11.41 | 1.80518 / 25.4 | element 5 |
| 10 | 249.78 | d10 | air |  |
| 11 | 153.5 | 12.68 | 1.7725 / 49.6 | element 6 |
| 12 | 1331.37 | 8.25 | air |  |
| 13 | 103.31 | 14.68 | 1.713 / 53.8 | element 7 |
| 14 | 305.88 | 0.48 | air |  |
| 15 | 94.69 | 12.04 | 1.60311 / 60.7 | element 8 |
| 16 | 199.18 | 5.39 | air |  |
| 17 | 4262.77 | 10.78 | 1.84666 / 23.9 | element 9 |
| 18 | 64.24 | 10.78 | air |  |
| 19 | 292.13 | 12.04 | 1.7495 / 35.3 | element 10 |
| 20 | -173.38 | d20 | air |  |
| 21 | -347.64 | 11.67 | 1.60342 / 38 | element 11 |
| 22 | -181.94 | 6.73 | 1.79952 / 42.2 | element 12 |
| 23 | 250.16 | 3.72 | air |  |
| 24 | 290.86 | 9.44 | 1.6398 / 34.5 | element 13 |
| 25 | -290.86 | d25 | air |  |
| 26 | 1622.02 | 6.08 | 1.48749 / 70.1 | element 14 |
| 27 | -1622.02 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 192.6 | mm | 0.77 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 282.4 | mm | 1.13 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between surfaces 12 and 13, without a distance. The middle of the
  space is taken.
