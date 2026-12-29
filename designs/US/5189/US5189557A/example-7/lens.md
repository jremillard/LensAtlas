# Zoom lens, 21 elements, 36.29 to 342.08 mm, f/3.4 to 5.7

- lens: US5189557A/example-7
- source: US5189557A
- example: Example 7, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.29 to 342.08
- f_number: 3.4 to 5.7
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 21 elements with spherical surfaces only. The focal length is 36.29 to 342.08 mm at f/3.4 to
5.7, with a half field of 30.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 | d24 | d32 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.29 | 3.4 | 30.5 | 1.81 | 38.38 | 2.78 | 18.48 | 6.36 | 56.125319 |
| 2 | 135.23 | not given | not given | 50.04 | 12.4 | 12.2 | 8.35 | 10.47 | 78.661365 |
| 3 | 342.08 | 5.7 | not given | 76.81 | 2.77 | 19.1 | 2.61 | 2.31 | 95.233626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.603 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 84.283 | 0.12 | air |  |
| 3 | 84.348 | 9.3 | 1.497 / 81.6 | element 2 |
| 4 | -330.569 | 0.15 | air |  |
| 5 | 72.746 | 7 | 1.497 / 81.6 | element 3 |
| 6 | 354.096 | d6 | air |  |
| 7 | 105.889 | 1.9 | 1.883 / 40.8 | element 4 |
| 8 | 30.752 | 5 | air |  |
| 9 | -374.461 | 1.5 | 1.804 / 46.6 | element 5 |
| 10 | 35.598 | 4.1 | 1.69895 / 30.1 | element 6 |
| 11 | -3452.135 | 2.6 | air |  |
| 12 | -43.226 | 1.6 | 1.83481 / 42.7 | element 7 |
| 13 | 43.226 | 3.9 | 1.84666 / 23.9 | element 8 |
| 14 | -179.163 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 178.565 | 2.5 | 1.6516 / 58.5 | element 9 |
| 17 | -86.703 | 0.15 | air |  |
| 18 | 44.23 | 5.1 | 1.51112 / 60.5 | element 10 |
| 19 | -44.23 | 0.12 | air |  |
| 20 | -43.131 | 1.5 | 1.68893 / 31.1 | element 11 |
| 21 | -1170.951 | d21 | air |  |
| 22 | -55.745 | 2 | 1.6516 / 58.5 | element 12 |
| 23 | 31.534 | 3.6 | 1.85026 / 32.3 | element 13 |
| 24 | 160.788 | d24 | air |  |
| 25 | -385.105 | 1.5 | 1.84666 / 23.9 | element 14 |
| 26 | 84.584 | 5.3 | 1.51633 / 64.1 | element 15 |
| 27 | -44.321 | 0.15 | air |  |
| 28 | 71.035 | 4.4 | 1.60311 / 60.7 | element 16 |
| 29 | -78.923 | 0.15 | air |  |
| 30 | 42.674 | 6.8 | 1.48749 / 70.2 | element 17 |
| 31 | -42.674 | 1.5 | 1.83481 / 42.7 | element 18 |
| 32 | -3581.258 | d32 | air |  |
| 33 | -367.086 | 1.5 | 1.83481 / 42.7 | element 19 |
| 34 | 38.786 | 3.3 | air |  |
| 35 | -157.328 | 1.5 | 1.8061 / 40.9 | element 20 |
| 36 | 79.222 | 0.8 | air |  |
| 37 | 59.228 | 4.8 | 1.69895 / 30.1 | element 21 |
| 38 | -70.13 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.29 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 135.23 | mm | 0.541 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 342.08 | mm | 1.37 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
