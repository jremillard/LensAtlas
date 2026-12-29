# Zoom lens, 19 elements, 36.38 to 342.6 mm, f/3.4 to 5.7

- lens: US5189557A/example-4
- source: US5189557A
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.38 to 342.6
- f_number: 3.4 to 5.7
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 19 elements with spherical surfaces only. The focal length is 36.38 to 342.6 mm at f/3.4 to
5.7, with a half field of 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.38 | 3.4 | 31 | 1.91 | 36.53 | 3.21 | 19.02 | 12.21 | 7.98 | 37.703714 |
| 2 | 135.94 | not given | not given | 47.76 | 14.25 | 14.8 | 7.43 | 17.91 | 24.56 | 37.706925 |
| 3 | 342.6 | 5.7 | not given | 71.91 | 3.53 | 19.89 | 2.34 | 2.05 | 51.15 | 37.671245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.328 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.323 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -517.234 | 0.2 | air |  |
| 4 | 73.048 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 701.883 | d5 | air |  |
| 6 | 3688.551 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 30.295 | 6.4 | air |  |
| 8 | -81.938 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 86.344 | 1 | air |  |
| 10 | 50.054 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -50.06 | 0.4 | air |  |
| 12 | -48.791 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 77.118 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 80.689 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -78.145 | 0.2 | air |  |
| 17 | 33.922 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -60.883 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 217.109 | d19 | air |  |
| 20 | -48.964 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 33.635 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 306.347 | d22 | air |  |
| 23 | -93.044 | 3.6 | 1.5725 / 57.8 | element 13 |
| 24 | -34.64 | 0.2 | air |  |
| 25 | 149.086 | 3.5 | 1.56384 / 60.7 | element 14 |
| 26 | -84.511 | 0.2 | air |  |
| 27 | 43.403 | 7 | 1.497 / 81.6 | element 15 |
| 28 | -32.741 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | 727.72 | d29 | air |  |
| 30 | 119.953 | 3.2 | 1.72825 / 28.5 | element 17 |
| 31 | -102.395 | 1.5 | 1.804 / 46.6 | element 18 |
| 32 | 45.937 | d32 | air |  |
| 33 | 800 | 2 | 1.60311 / 60.7 | element 19 |
| 34 | 500 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.38 | mm | 0.146 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 135.94 | mm | 0.544 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 342.6 | mm | 1.37 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
