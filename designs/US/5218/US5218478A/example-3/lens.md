# Zoom lens, 4 elements, 39.3 to 67.77 mm, f/5.7 to 9.8

- lens: US5218478A/example-3
- source: US5218478A
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 67.77
- f_number: 5.7 to 9.8
- half_field_deg: 28.8 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 4 elements and
one aspheric surface. The focal length is 39.3 to 67.77 mm at f/5.7 to 9.8, with a half field of
28.8 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 39.3 | 5.7 | 28.8 | 21.59 | 8.954548 |
| 2 | 50.69 | not given | not given | 16.98 | 19.897268 |
| 3 | 67.77 | 9.8 | 17.7 | 12.98 | 36.271118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.39 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 27.91 | 9.18 | air |  |
| 3 | 2156.21 | 2 | 1.497 / 81.6 | element 2 |
| 4 | -19.37 | 1.5 | air |  |
| 5 | infinity | 3.5 | air | stop |
| 6 | -51.94 | 2 | 1.48749 / 70.2 | element 3 |
| 7 | -18.69 | d7 | air |  |
| 8 | -20.67 | 1.7 | 1.71299 / 53.8 | element 4 |
| 9 | 497.96 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.24E-05 | 8.33E-08 | -9.04E-09 | 8.76E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50.69 | mm | 0.203 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.77 | mm | 0.271 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
