# Zoom lens, 20 elements, 11.28 to 169.21 mm, f/1.6 to 1.8

- lens: US7423687B2/table-1
- source: US7423687B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.28 to 169.21
- f_number: 1.6 to 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image-taking lens system and image-taking
system". It has 20 elements with spherical surfaces only. The focal length is 11.28 to 169.21 mm at
f/1.6 to 1.8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 11.28 | 1.6 | not given | 1.68 | 110.05 | 2.05 | 5.996602 |
| 2 | 169.21 | 1.8 | not given | 71.22 | 2.07 | 40.49 | 6.00377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.367 | 3.09 | 1.68893 / 31.1 | element 1 |
| 2 | 79.603 | 1.65 | air |  |
| 3 | 81.681 | 18.99 | 1.48749 / 70.2 | element 2 |
| 4 | -434.228 | 0.21 | air |  |
| 5 | 79.677 | 14.09 | 1.51633 / 64.2 | element 3 |
| 6 | 581.252 | d6 | air |  |
| 7 | 70.957 | 1.65 | 1.7725 / 49.6 | element 4 |
| 8 | 29.208 | 6.76 | air |  |
| 9 | -2104.508 | 1.51 | 1.7725 / 49.6 | element 5 |
| 10 | 59.821 | 8.57 | air |  |
| 11 | -32.422 | 1.51 | 1.7725 / 49.6 | element 6 |
| 12 | 345.764 | 4.32 | 1.92286 / 21.3 | element 7 |
| 13 | -65.282 | d13 | air |  |
| 14 | -535.129 | 6.13 | 1.48749 / 70.2 | element 8 |
| 15 | -50.924 | 0.21 | air |  |
| 16 | 263.617 | 8.55 | 1.64 / 60.1 | element 9 |
| 17 | -47.422 | 1.65 | 1.80518 / 25.4 | element 10 |
| 18 | -147.421 | 0.21 | air |  |
| 19 | 53.825 | 7.03 | 1.48749 / 70.2 | element 11 |
| 20 | -646.25 | d20 | air |  |
| 21 | infinity | 5.99 | air | stop |
| 22 | -32.115 | 0.96 | 1.6516 / 58.5 | element 12 |
| 23 | 34.056 | 2.12 | 1.69895 / 30.1 | element 13 |
| 24 | 48.73 | 8.83 | air |  |
| 25 | -28.631 | 1.03 | 1.64 / 60.1 | element 14 |
| 26 | -363.738 | 5.73 | 1.68893 / 31.1 | element 15 |
| 27 | -25.491 | 26 | air |  |
| 28 | 178.578 | 6.86 | 1.48749 / 70.2 | element 16 |
| 29 | -30.144 | 1.51 | 1.7552 / 27.5 | element 17 |
| 30 | -38.17 | 1.99 | air |  |
| 31 | 134.974 | 1.31 | 1.7552 / 27.5 | element 18 |
| 32 | 27.786 | 5.89 | 1.51118 / 51 | element 19 |
| 33 | -226.031 | 0.19 | air |  |
| 34 | 36.742 | 3.6 | 1.48749 / 70.2 | element 20 |
| 35 | 163.132 | 5.7 | air |  |
| 36 | infinity | 47.57 | 1.51633 / 64.2 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.28 | mm | 0.0451 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 169.21 | mm | 0.677 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
