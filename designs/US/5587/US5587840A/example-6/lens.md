# Zoom lens, 7 elements, 28.99 to 81.9 mm, f/4.95 to 8.5

- lens: US5587840A/example-6
- source: US5587840A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.99 to 81.9
- f_number: 4.95 to 8.5
- half_field_deg: 36.75 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.99 to 81.9 mm at f/4.95 to 8.5, with a half field of 36.75 to 14.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 28.99 | 4.95 | 36.75 | 0.5 | 3.68 | 10.88 | 6.758139 |
| 2 | 59.96 | not given | not given | 8.55 | 11.49 | 4.97 | 26.650454 |
| 3 | 81.9 | 8.5 | 14.8 | 13.27 | 15.27 | 3 | 38.958489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.529 | 3.5 | 1.48749 / 70.2 | element 1 |
| 2 | -32.259 | 0.1 | air |  |
| 3 | -32.785 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | -181.475 | d4 | air |  |
| 5 | 15.377 | 2.11 | 1.728249 / 28.5 | element 3 |
| 6 | 27.777 | 2.63 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -9.906 | 1 | 1.834 / 37.2 | element 4 |
| 9 | -23.415 | 0.1 | air |  |
| 10 | 54.73 | 3.64 | 1.48749 / 70.2 | element 5 |
| 11 | -13.454 | 0.1 | air |  |
| 12 | 189.135 | 3.26 | 1.583126 / 59.4 | element 6 |
| 13 | -16.324 | d13 | air | asphere |
| 14 | -10.255 | 2 | 1.66532 / 55.4 | element 7, asphere |
| 15 | -2382.928 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.16765 | 1.2251E-05 | 4.52854E-07 | -1.8723E-09 | -1.7697E-13 |
| 14 | -0.604346 | 1.17531E-04 | 2.17127E-07 | -3.18452E-09 | 1.17026E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.99 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 59.96 | mm | 0.24 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 81.9 | mm | 0.328 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
