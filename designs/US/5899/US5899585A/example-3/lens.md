# Zoom lens, 10 elements, 28.98 to 77.36 mm, f/3.45 to 5.88

- lens: US5899585A/example-3
- source: US5899585A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 77.36
- f_number: 3.45 to 5.88
- half_field_deg: 36.74 to 15.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 28.98 to 77.36 mm at f/3.45 to 5.88, with
a half field of 36.74 to 15.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.98 | 3.45 | 36.745 | 34.01 | 3.19 | 37.889725 |
| 2 | 50 | not given | not given | 12.05 | 18.05 | 37.872428 |
| 3 | 77.36 | 5.88 | 15.625 | 1.34 | 37.39 | 37.854025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.832 | 2.7 | 1.58913 / 61.2 | element 1 |
| 2 | 419.833 | 0.15 | air |  |
| 3 | 45.002 | 1.5 | 1.70154 / 41.2 | element 2 |
| 4 | 17.317 | 10.48 | air |  |
| 5 | -67.469 | 1.3 | 1.63854 / 55.4 | element 3 |
| 6 | 46.156 | 0.34 | air |  |
| 7 | 30.336 | 4.28 | 1.72825 / 28.5 | element 4 |
| 8 | 190.281 | d8 | air |  |
| 9 | 32.896 | 2.7 | 1.6968 / 55.5 | element 5 |
| 10 | -169.409 | 1.15 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 20.953 | 2.5 | 1.6516 / 58.5 | element 6 |
| 13 | 63.706 | 0.84 | air |  |
| 14 | -225.623 | 8.29 | 1.74077 / 27.8 | element 7 |
| 15 | 16.291 | 1.22 | air |  |
| 16 | 45.41 | 2.36 | 1.57501 / 41.5 | element 8 |
| 17 | -40.133 | d17 | air |  |
| 18 | -54.996 | 1.3 | 1.65844 / 50.9 | element 9 |
| 19 | 82.97 | 0.38 | air |  |
| 20 | 130.239 | 3.66 | 1.51742 / 52.4 | element 10 |
| 21 | -37.937 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 77.36 | mm | 0.309 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
