# Zoom lens, 19 elements, 36 to 342.03 mm, f/3.4 to 5.7

- lens: US5189557A/example-5
- source: US5189557A
- example: Example 5, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.03
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 19 elements with spherical surfaces only. The focal length is 36 to 342.03 mm at f/3.4 to
5.7, with a half field of 31 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 2.51 | 37.04 | 3.41 | 18.37 | 16.35 | 41.03182 |
| 2 | 135.15 | not given | not given | 48.55 | 14.23 | 15.47 | 7.11 | 21.04 | 57.826125 |
| 3 | 342.03 | 5.7 | 3.6 | 72.81 | 3.24 | 20.8 | 1.98 | 1.36 | 87.98489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.465 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 75.765 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -554.123 | 0.2 | air |  |
| 4 | 72.396 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 675.476 | d5 | air |  |
| 6 | 2263.624 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 28.724 | 6.4 | air |  |
| 8 | -88.074 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 88.753 | 1 | air |  |
| 10 | 48.351 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -55.339 | 0.8 | air |  |
| 12 | -50.526 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 92.11 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 82.762 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -73.207 | 0.2 | air |  |
| 17 | 35.639 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -69.026 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 201.032 | d19 | air |  |
| 20 | -45.209 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 36.385 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 368.288 | d22 | air |  |
| 23 | -93.903 | 3.6 | 1.5725 / 57.8 | element 13 |
| 24 | -34.464 | 0.2 | air |  |
| 25 | 172.252 | 3.5 | 1.56384 / 60.7 | element 14 |
| 26 | -85.584 | 0.2 | air |  |
| 27 | 47.027 | 7 | 1.497 / 81.6 | element 15 |
| 28 | -33.516 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | -2606.961 | d29 | air |  |
| 30 | 384.741 | 1.5 | 1.804 / 46.6 | element 17 |
| 31 | 49.296 | 2 | air |  |
| 32 | 262.625 | 1.5 | 1.7725 / 49.6 | element 18 |
| 33 | 94.644 | 3 | 1.80518 / 25.4 | element 19 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 135.15 | mm | 0.541 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 342.03 | mm | 1.37 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
