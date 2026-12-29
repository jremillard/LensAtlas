# Zoom lens, 6 elements, 31.99 to 74 mm, f/4 to 9.25

- lens: US5757556A/example-6
- source: US5757556A
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.99 to 74
- f_number: 4 to 9.25
- half_field_deg: 34.05 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 31.99 to 74 mm at f/4 to 9.25, with a half field of 34.05 to 16.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.12 behind surface 4, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 31.99 | 4 | 34.05 | 11.69 | 6.521702 |
| 2 | 51.63 | not given | not given | 5.03 | 25.107363 |
| 3 | 74 | 9.25 | 16.3 | 1.75 | 46.271966 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.52 | 1.5 | 1.531717 / 48.9 | element 1 |
| 2 | 17.29 | 0.81 | air |  |
| 3 | -103.08 | 1.06 | 1.658296 / 57.3 | element 2 |
| 4 | 187.54 | 4.24 | air | asphere |
| 5 | 63.04 | 1.12 | 1.846659 / 23.8 | element 3 |
| 6 | 21.09 | 0.99 | air |  |
| 7 | 25.14 | 2.97 | 1.571351 / 53 | element 4 |
| 8 | -12.23 | d8 | air |  |
| 9 | -34.61 | 2.87 | 1.6727 / 32.1 | element 5, asphere |
| 10 | -24.63 | 5.42 | air | asphere |
| 11 | -11.41 | 1.5 | 1.712995 / 53.8 | element 6 |
| 12 | -78.31 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.323E-04 | 7.779E-07 | 2.058E-08 | 0 |
| 9 | 0 | -1.096E-06 | 5.505E-07 | -1.631E-09 | -1.494E-11 |
| 10 | 0 | -3.377E-05 | 1.094E-07 | 1.079E-09 | -2.895E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.99 | mm | 0.128 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 51.63 | mm | 0.207 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 74 | mm | 0.296 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop between the front and the rear part of the first lens group, that is
  between surfaces 4 and 5
