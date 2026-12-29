# Zoom lens, 10 elements, 2.28 to 5.81 mm, f/1.45

- lens: US6392815B1/embodiment-2
- source: US6392815B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.28 to 5.81
- f_number: 1.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Small-sized, large-aperture, wide-angle
zoom lens". It has 10 elements with spherical surfaces only. The focal length is 2.28 to 5.81 mm at
f/1.45. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2.28 | 1.45 | not given | 18.29 | 1 | 4.652956 |
| 2 | 5.81 | 1.45 | not given | 2 | 11.88 | 4.652893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.385 | 1 | 1.755 / 52.3 | element 1 |
| 2 | 9.683 | 4.56 | air |  |
| 3 | -117.053 | 2 | 1.84665 / 23.8 | element 2 |
| 4 | -25.081 | 0.1 | air |  |
| 5 | -46.003 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 15.553 | d6 | air |  |
| 7 | 39.437 | 1.97 | 1.84665 / 23.8 | element 4 |
| 8 | -17.4 | 3.43 | air |  |
| 9 | -7.425 | 2.45 | 1.76182 / 26.5 | element 5 |
| 10 | 19.514 | 0.75 | air |  |
| 11 | -57.725 | 2.05 | 1.62041 / 60.3 | element 6 |
| 12 | -10.85 | 0.1 | air |  |
| 13 | 29.236 | 3.1 | 1.71299 / 53.8 | element 7 |
| 14 | -11.459 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | -8.41 | 4.9 | 1.80517 / 25.4 | element 8 |
| 17 | 17.927 | 0.16 | air |  |
| 18 | 29.364 | 1.97 | 1.804 / 46.6 | element 9 |
| 19 | -11.492 | 0.1 | air |  |
| 20 | 11.398 | 1.92 | 1.755 / 52.3 | element 10 |
| 21 | -43.821 | 1 | air |  |
| 22 | infinity | 3.76 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.28 | mm | 0.00912 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.81 | mm | 0.0232 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
