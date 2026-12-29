# Zoom lens, 20 elements, 9.08 to 149.78 mm, f/1.99 to 2.6

- lens: US6351336B1/embodiment-1
- source: US6351336B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.08 to 149.78
- f_number: 1.99 to 2.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Attachment lens for short distance
shots". It has 20 elements with spherical surfaces only. The focal length is 9.08 to 149.78 mm at
f/1.99 to 2.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 9.08 | 1.99 | not given | 0.96 | 52.29 | 2.45 | 10.379862 |
| 2 | 36.31 | not given | not given | 35.05 | 14.16 | 6.49 | 10.370981 |
| 3 | 149.78 | 2.6 | not given | 50.4 | 3.72 | 1.58 | 10.36769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1500 | 2.35 | 1.80517 / 25.4 | element 1 |
| 2 | 83 | 12.71 | 1.48749 / 70.2 | element 2 |
| 3 | -180.55 | 7.01 | air |  |
| 4 | 100.1 | 7.22 | 1.61772 / 49.8 | element 3 |
| 5 | -1650 | 0.12 | air |  |
| 6 | 59.44 | 6.35 | 1.74319 / 49.3 | element 4 |
| 7 | 170.8 | d7 | air |  |
| 8 | 101.3 | 0.82 | 1.8348 / 42.7 | element 5 |
| 9 | 14.21 | 4.71 | air |  |
| 10 | -114.5 | 0.82 | 1.80609 / 40.9 | element 6 |
| 11 | 29.08 | 2.99 | air |  |
| 12 | 22.9 | 4.87 | 1.84665 / 23.9 | element 7 |
| 13 | -36.14 | 0.29 | air |  |
| 14 | -29.7 | 0.82 | 1.834 / 37.1 | element 8 |
| 15 | 46.5 | d15 | air |  |
| 16 | -24.93 | 0.82 | 1.79951 / 42.2 | element 9 |
| 17 | 27.5 | 3.42 | 1.84665 / 23.9 | element 10 |
| 18 | -1230 | d18 | air |  |
| 19 | infinity | 3.2 | air | stop |
| 20 | -141 | 4.31 | 1.51454 / 54.6 | element 11 |
| 21 | -29.3 | 0.12 | air |  |
| 22 | 74.1 | 4.63 | 1.51454 / 54.6 | element 12 |
| 23 | -74.1 | 0.19 | air |  |
| 24 | 46 | 7.62 | 1.48749 / 70.2 | element 13 |
| 25 | -34.56 | 2 | 1.80609 / 40.9 | element 14 |
| 26 | 505 | 9.43 | air |  |
| 27 | 335.5 | 4.55 | 1.5168 / 64.2 | element 15 |
| 28 | -47 | 11.74 | air |  |
| 29 | 30.4 | 6.45 | 1.53172 / 48.9 | element 16 |
| 30 | -30.4 | 1.3 | 1.834 / 37.1 | element 17 |
| 31 | 23.8 | 2.38 | air |  |
| 32 | 56.77 | 6.37 | 1.48749 / 70.2 | element 18 |
| 33 | -18.5 | 1.3 | 1.79951 / 42.2 | element 19 |
| 34 | -66.05 | 0.2 | air |  |
| 35 | 68.9 | 5.43 | 1.51824 / 58.9 | element 20 |
| 36 | -25.1 | 0 | air |  |
| 37 | infinity | 33 | 1.58266 / 46.4 |  |
| 38 | infinity | 13.2 | 1.51633 / 64 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.08 | mm | 0.0363 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 36.31 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 149.78 | mm | 0.599 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
