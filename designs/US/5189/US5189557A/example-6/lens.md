# Zoom lens, 18 elements, 36 to 342.08 mm, f/3.4 to 5.7

- lens: US5189557A/example-6
- source: US5189557A
- example: Example 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.08
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 18 elements with spherical surfaces only. The focal length is 36 to 342.08 mm at f/3.4 to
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 1.9 | 36.38 | 3.41 | 19.09 | 12.46 | 46.102118 |
| 2 | 135.13 | not given | not given | 47.75 | 14.1 | 15.24 | 7.26 | 18.56 | 62.27153 |
| 3 | 342.08 | 5.7 | 3.6 | 71.9 | 3.38 | 20.46 | 2.04 | 1.99 | 89.533493 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.932 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.351 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -517.376 | 0.2 | air |  |
| 4 | 72.811 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 666.312 | d5 | air |  |
| 6 | 2620.276 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 30.65 | 6.4 | air |  |
| 8 | -82.213 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 88.1 | 1 | air |  |
| 10 | 50.008 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -49.858 | 0.4 | air |  |
| 12 | -49.128 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 72.028 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 79.236 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -78.812 | 0.2 | air |  |
| 17 | 33.644 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -60.612 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 205.705 | d19 | air |  |
| 20 | -48.716 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 33.505 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 311.637 | d22 | air |  |
| 23 | -92.861 | 3.6 | 1.5725 / 57.8 | element 13 |
| 24 | -34.629 | 0.2 | air |  |
| 25 | 145.251 | 3.5 | 1.56384 / 60.7 | element 14 |
| 26 | -84.507 | 0.2 | air |  |
| 27 | 43.361 | 7 | 1.497 / 81.6 | element 15 |
| 28 | -32.77 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | 644.721 | d29 | air |  |
| 30 | 124.356 | 3.2 | 1.72825 / 28.5 | element 17 |
| 31 | -96.916 | 1.5 | 1.804 / 46.6 | element 18 |
| 32 | 46.873 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 135.13 | mm | 0.541 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 342.08 | mm | 1.37 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
