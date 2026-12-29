# Zoom lens, 16 elements, 36.17 to 131.51 mm, f/4.6 to 5.8

- lens: US5241420A/embodiment-6
- source: US5241420A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.17 to 131.51
- f_number: 4.6 to 5.8
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 36.17 to 131.51 mm at f/4.6 to 5.8, with a half field
of 30.9 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.17 | 4.6 | 30.9 | 0.95 | 17.5 | 8.267 | 3.88 | 41.807467 |
| 2 | 68.97 | not given | not given | 13.696 | 8.885 | 4.703 | 15.98 | 41.808567 |
| 3 | 131.51 | 5.8 | 9.3 | 23.55 | 0.74 | 2.83 | 29.357 | 41.810547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.9429 | 1.94 | 1.80518 / 25.43 | element 1 |
| 2 | 51.844 | 5.6 | 1.60311 / 60.7 | element 2 |
| 3 | -316.7682 | 0.15 | air |  |
| 4 | 31.4876 | 4 | 1.497 / 81.61 | element 3 |
| 5 | 69.0005 | d5 | air |  |
| 6 | 58.1533 | 1.05 | 1.7859 / 44.18 | element 4 |
| 7 | 14.7526 | 4.35 | air |  |
| 8 | -47.3835 | 0.85 | 1.7725 / 49.66 | element 5 |
| 9 | 75.9347 | 0.1 | air |  |
| 10 | 28.2357 | 3.5 | 1.84666 / 23.78 | element 6 |
| 11 | -29.9043 | 0.81 | 1.7725 / 49.66 | element 7 |
| 12 | -150.6929 | 0.7692 | air |  |
| 13 | -29.6976 | 0.85 | 1.8503 / 32.18 | element 8 |
| 14 | -420.0608 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 41.5793 | 2.38 | 1.603 / 65.48 | element 9 |
| 17 | -47.0682 | 0.15 | air |  |
| 18 | 35.8643 | 2.48 | 1.50378 / 66.81 | element 10 |
| 19 | -260.0258 | 0.545 | air |  |
| 20 | -34.2587 | 1.21 | 1.80518 / 25.43 | element 11 |
| 21 | -409.2064 | d21 | air |  |
| 22 | 72.5368 | 2.46 | 1.74077 / 27.79 | element 12 |
| 23 | -72.1309 | 1.1599 | air |  |
| 24 | 40.4038 | 2 | 1.80518 / 25.43 | element 13 |
| 25 | 18.5915 | 2.1 | air |  |
| 26 | 85.7494 | 2.32 | 1.48749 / 70.2 | element 14 |
| 27 | -60.3714 | 2 | air |  |
| 28 | 18.1062 | 2.64 | 1.51728 / 69.68 | element 15 |
| 29 | 19.6489 | d29 | air |  |
| 30 | 46.0868 | 2.2 | 1.51728 / 69.68 | element 16 |
| 31 | 37.8442 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.17 | mm | 0.145 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 68.97 | mm | 0.276 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 131.51 | mm | 0.526 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
