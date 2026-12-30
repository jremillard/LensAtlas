# Zoom lens, 22 elements, 9 to 126 mm, f/1.9 to 2.1

- lens: US5760967A/example-6
- source: US5760967A
- example: Example 6, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 126
- f_number: 1.9 to 2.1
- half_field_deg: 31.45 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 9 to 126 mm at f/1.9 to 2.1, with a half field of 31.45 to 2.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 1.9 | 31.45 | 0.9 | 47.5 | 3.3 | 8.268304 |
| 2 | 28.46 | not given | not given | 29.87 | 13.91 | 7.92 | 8.269366 |
| 3 | 126 | 2.1 | 2.5 | 47.33 | 3.56 | 0.81 | 8.28967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -268.28 | 2.5 | 1.76859 / 26.5 | element 1 |
| 2 | 155.18 | 3.25 | air |  |
| 3 | 218.67 | 9.08 | 1.43496 / 95.1 | element 2 |
| 4 | -245.12 | 13.18 | air |  |
| 5 | 273.95 | 9.66 | 1.49845 / 81.6 | element 3 |
| 6 | -152.54 | 0.15 | air |  |
| 7 | 110.93 | 8.65 | 1.49845 / 81.6 | element 4 |
| 8 | -470.97 | 0.15 | air |  |
| 9 | 50.11 | 6.22 | 1.69979 / 55.5 | element 5 |
| 10 | 83.23 | d10 | air |  |
| 11 | 52.49 | 1 | 1.88814 / 40.8 | element 6 |
| 12 | 16.08 | 4.89 | air |  |
| 13 | -184.06 | 0.8 | 1.80811 / 46.6 | element 7 |
| 14 | 312.48 | 3.84 | air |  |
| 15 | -19.58 | 0.8 | 1.77621 / 49.6 | element 8 |
| 16 | 24.9 | 4.63 | 1.85501 / 23.9 | element 9 |
| 17 | -52.52 | d17 | air |  |
| 18 | -25.33 | 0.9 | 1.77621 / 49.6 | element 10 |
| 19 | 78.18 | 2.71 | 1.81265 / 25.4 | element 11 |
| 20 | -135.54 | d20 | air |  |
| 21 | infinity | 2.99 | air | stop |
| 22 | 192.33 | 5.85 | 1.72794 / 38 | element 12 |
| 23 | -29.38 | 0.1 | air |  |
| 24 | 62.9 | 7.03 | 1.48915 / 70.2 | element 13 |
| 25 | -25.31 | 1.4 | 1.88814 / 40.8 | element 14 |
| 26 | -133.09 | 0.1 | air |  |
| 27 | 54.58 | 7.19 | 1.51678 / 54.7 | element 15 |
| 28 | -27.97 | 1.5 | 1.82017 / 46.6 | element 16 |
| 29 | 109.75 | 20.13 | air |  |
| 30 | 432.94 | 6.58 | 1.5343 / 48.9 | element 17 |
| 31 | -35.06 | 0.15 | air |  |
| 32 | -225.5 | 1.5 | 1.83932 / 37.2 | element 18 |
| 33 | 32.91 | 5.88 | 1.48915 / 70.2 | element 19 |
| 34 | -180.72 | 0.15 | air |  |
| 35 | 93.34 | 6.22 | 1.48915 / 70.2 | element 20 |
| 36 | -34.43 | 1.4 | 1.83932 / 37.2 | element 21 |
| 37 | -66.84 | 0.15 | air |  |
| 38 | 60.13 | 4.88 | 1.48915 / 70.2 | element 22 |
| 39 | -100.76 | 3.4 | air |  |
| 40 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 28.46 | mm | 0.114 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent says that the index is at the d line, but all 16 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.43496 is the glass or plastic with 1.43385 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
