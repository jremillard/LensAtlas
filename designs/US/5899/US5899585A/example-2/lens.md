# Zoom lens, 10 elements, 28.98 to 77.24 mm, f/3.46 to 5.88

- lens: US5899585A/example-2
- source: US5899585A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 77.24
- f_number: 3.46 to 5.88
- half_field_deg: 36.74 to 15.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 28.98 to 77.24 mm at f/3.46 to 5.88, with
a half field of 36.74 to 15.65 degrees. The table gives 3 positions.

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
| 1 | 28.98 | 3.46 | 36.745 | 33.01 | 3.02 | 37.895313 |
| 2 | 50 | not given | not given | 11.68 | 17.92 | 37.881611 |
| 3 | 77.24 | 5.88 | 15.65 | 1.32 | 37.22 | 37.832882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.258 | 2.7 | 1.58913 / 61.2 | element 1 |
| 2 | 562.347 | 0.15 | air |  |
| 3 | 57.493 | 1.5 | 1.70154 / 41.2 | element 2 |
| 4 | 17.462 | 9.7 | air |  |
| 5 | -68.048 | 1.3 | 1.60311 / 60.7 | element 3 |
| 6 | 53.454 | 0.52 | air |  |
| 7 | 31.165 | 3.61 | 1.76182 / 26.5 | element 4 |
| 8 | 122.647 | d8 | air |  |
| 9 | 32.461 | 2.98 | 1.63854 / 55.4 | element 5 |
| 10 | -92.028 | 1.01 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 22.468 | 2.28 | 1.66672 / 48.3 | element 6 |
| 13 | 58.774 | 1 | air |  |
| 14 | -122.788 | 10.49 | 1.78472 / 25.7 | element 7 |
| 15 | 17.495 | 0.89 | air |  |
| 16 | 33.488 | 2.7 | 1.58144 / 40.8 | element 8 |
| 17 | -38.036 | d17 | air |  |
| 18 | -65.881 | 1.3 | 1.65844 / 50.9 | element 9 |
| 19 | 83.201 | 0.73 | air |  |
| 20 | 407.244 | 3.48 | 1.54814 / 45.8 | element 10 |
| 21 | -40.82 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.24 | mm | 0.309 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
