# Zoom lens, 16 elements, 9.15 to 99.98 mm, f/2.9 to 3.6

- lens: US7315424B2/example-2
- source: US7315424B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.15 to 99.98
- f_number: 2.9 to 3.6
- half_field_deg: 31 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 2 aspheric surfaces. The focal length is 9.15 to 99.98 mm at f/2.9
to 3.6, with a half field of 31 to 3.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d21 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.15 | 2.9 | 31 | 1 | 41.86 | 3.57 | 24.04 | 4 | 4.280502 |
| 2 | 30.19 | not given | not given | 25.16 | 17.7 | 14.11 | 10.46 | 7.04 | 4.278551 |
| 3 | 99.98 | 3.6 | 3.15 | 41 | 1.86 | 19.01 | 8.71 | 3.89 | 4.28341 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.739 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 47.511 | 7.7 | 1.51633 / 64.1 | element 2 |
| 3 | -501.575 | 0.4 | air |  |
| 4 | 43.329 | 4.3 | 1.6968 / 55.5 | element 3 |
| 5 | 150.256 | d5 | air |  |
| 6 | 238.653 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 12.713 | 5.2 | air |  |
| 8 | -47.834 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 92.869 | 0.4 | air |  |
| 10 | 21.69 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | -63.517 | 0.95 | 1.83481 / 42.7 | element 7 |
| 12 | 34.805 | d12 | air |  |
| 13 | infinity | 2.86 | air | stop |
| 14 | 42.754 | 2.6 | 1.6968 / 55.5 | element 8 |
| 15 | -37.933 | 0.5 | air |  |
| 16 | 55.425 | 2.5 | 1.48749 / 70.2 | element 9 |
| 17 | -38.721 | 0.9 | 1.63555 / 22.7 | element 10 |
| 18 | -18.542 | 0.8 | 1.84666 / 23.8 | element 11 |
| 19 | -104.088 | d19 | air |  |
| 20 | -33.97 | 1.2 | 1.58313 / 59.4 | element 12, asphere |
| 21 | 627.516 | d21 | air |  |
| 22 | 24.892 | 4 | 1.6968 / 55.5 | element 13 |
| 23 | -61.502 | 0.2 | air |  |
| 24 | 18.234 | 5 | 1.497 / 81.5 | element 14 |
| 25 | -29.501 | 0.8 | 1.8061 / 33.3 | element 15 |
| 26 | 21.561 | 2 | air |  |
| 27 | -63.865 | 2.1 | 1.58313 / 59.4 | element 16 |
| 28 | -33.75 | d28 | air | asphere |
| 29 | infinity | 3.5 | 1.51633 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | -7.82015 | -1.93647E-05 | 2.08784E-07 | -2.36483E-09 |
| 28 | -1.58559 | 6.3379E-05 | -6.19819E-08 | -3.59058E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.15 | mm | 0.0366 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30.19 | mm | 0.121 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 99.98 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
