# Zoom lens, 10 elements, 1 to 12.24 mm, f/1.85 to 2.14

- lens: US5754346A/example-16
- source: US5754346A
- example: Example 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.24
- f_number: 1.85 to 2.14
- half_field_deg: 34.55 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 1 to 12.24 mm at f/1.85 to 2.14, with a half field of 34.55 to
3.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.55 | 0.21 | 4.76 | 1.99 | 0.94376 |
| 2 | 3.25 | not given | not given | 2.92 | 2.05 | 1.17 | 1.768993 |
| 3 | 12.24 | 2.14 | 3.2 | 4.73 | 0.25 | 1.84 | 1.103994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.098 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.431 | 0.38 | air |  |
| 3 | 9.797 | 0.97 | 1.6968 / 55.5 | element 2 |
| 4 | -60.897 | 0.04 | air |  |
| 5 | 5.005 | 1.07 | 1.6968 / 55.5 | element 3 |
| 6 | 44.229 | d6 | air |  |
| 7 | 30.804 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.32 | 0.62 | air |  |
| 9 | -4.992 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 3.861 | 0.21 | air |  |
| 11 | 2.779 | 0.47 | 1.84666 / 23.8 | element 6 |
| 12 | 7.241 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 5.014 | 0.75 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -7.588 | d15 | air |  |
| 16 | 3.691 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 1.966 | 0.75 | 1.51633 / 64.2 | element 9 |
| 18 | -4.661 | 0.03 | air |  |
| 19 | 23.221 | 0.54 | 1.51633 / 64.2 | element 10 |
| 20 | -12.813 | 1.07 | air |  |
| 21 | infinity | 1.07 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000917642 | -6.87167E-03 | -1.70574E-04 | 1.5078E-05 | -4.76785E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 12.24 | mm | 0.049 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: example 16 prints 0.17 for space d15 at position 2. Example 27, the same lens, prints 1.17.
  With it the printed focal length 3.25 follows; 0.17 gives 3.196.
