# Zoom lens, 17 elements, 36.13 to 131.5 mm, f/4.6 to 5.83

- lens: US5241420A/embodiment-1
- source: US5241420A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.13 to 131.5
- f_number: 4.6 to 5.83
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 36.13 to 131.5 mm at f/4.6 to 5.83, with a half field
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.13 | 4.6 | 30.9 | 1.2 | 17.5 | 7.5 | 5.45 | 38.443116 |
| 2 | 68.93 | not given | not given | 13.445 | 8.899 | 3.744 | 18.921 | 38.443642 |
| 3 | 131.5 | 5.83 | 9.3 | 24.445 | 1.2 | 1.285 | 30.6 | 38.445849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7459 | 1.94 | 1.80518 / 25.43 | element 1 |
| 2 | 50.5189 | 5.6 | 1.60311 / 60.7 | element 2 |
| 3 | -274.783 | 0.15 | air |  |
| 4 | 31.114 | 4.3 | 1.497 / 81.61 | element 3 |
| 5 | 56.1103 | d5 | air |  |
| 6 | 78.2872 | 1.1 | 1.834 / 37.16 | element 4 |
| 7 | 15.5792 | 4.0968 | air |  |
| 8 | -96.8212 | 0.9 | 1.8061 / 40.95 | element 5 |
| 9 | 42.1872 | 0.15 | air |  |
| 10 | 26.0033 | 3.75 | 1.84666 / 23.78 | element 6 |
| 11 | -26.7562 | 0.8 | 1.7725 / 49.66 | element 7 |
| 12 | -223.3242 | 0.918 | air |  |
| 13 | -27.1344 | 0.85 | 1.834 / 37.16 | element 8 |
| 14 | -135.1278 | d14 | air |  |
| 15 | infinity | 1.15 | air | stop |
| 16 | 49.3507 | 2.38 | 1.6779 / 55.33 | element 9 |
| 17 | -58.3785 | 0.15 | air |  |
| 18 | 27.0622 | 2.48 | 1.48749 / 70.2 | element 10 |
| 19 | -224.2899 | 0.5237 | air |  |
| 20 | -42.6516 | 1.21 | 1.80518 / 25.43 | element 11 |
| 21 | 229.231 | d21 | air |  |
| 22 | 68.7773 | 2.46 | 1.74 / 28.29 | element 12 |
| 23 | -80.3757 | 0.55 | air |  |
| 24 | 46.9485 | 2 | 1.80518 / 25.43 | element 13 |
| 25 | 18.6656 | 2.1 | air |  |
| 26 | 82.2991 | 2.32 | 1.48749 / 70.2 | element 14 |
| 27 | -54.9843 | 0.15 | air |  |
| 28 | 17.5907 | 2.64 | 1.57501 / 41.49 | element 15 |
| 29 | 18.9925 | d29 | air |  |
| 30 | 249.1056 | 3.75 | 1.61293 / 37 | element 16 |
| 31 | -32.6587 | 1.15 | air |  |
| 32 | -29.6744 | 1.43 | 1.834 / 37.16 | element 17 |
| 33 | -223.2953 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 68.93 | mm | 0.276 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
