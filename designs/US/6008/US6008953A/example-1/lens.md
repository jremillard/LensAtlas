# Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75

- lens: US6008953A/example-1
- source: US6008953A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 78
- f_number: 3.62 to 9.75
- half_field_deg: 36.75 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.95 to 78 mm at f/3.62 to 9.75, with a half field of 36.75 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.95 | 3.62 | 36.75 | 11.12 | 7.808078 |
| 2 | 56.91 | not given | not given | 3.56 | 36.753714 |
| 3 | 78 | 9.75 | 15.5 | 1.45 | 58.551667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.54 | 1.5 | 1.72874 / 49.2 | element 1 |
| 2 | 145.49 | 0.28 | air | asphere |
| 3 | 65.99 | 5.48 | 1.51633 / 64.2 | element 2 |
| 4 | -13.37 | 0.24 | air |  |
| 5 | -11.02 | 1 | 1.84665 / 23.8 | element 3 |
| 6 | -13.51 | 0.54 | air |  |
| 7 | -109.76 | 2.8 | 1.48749 / 70.2 | element 4 |
| 8 | -11.25 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -75.2 | 2.8 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -41.06 | 4.92 | air | asphere |
| 12 | -10.17 | 1.5 | 1.77249 / 49.6 | element 6 |
| 13 | -41.89 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.606 | 1.876E-04 | 1.895E-06 | -6.44E-09 | 6.828E-10 |
| 10 | 65.95 | 8.199E-05 | 1.02E-06 | -1.057E-08 | 1.944E-10 |
| 11 | -1 | 6.831E-06 | 6.229E-07 | -1.408E-08 | 1.871E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 56.91 | mm | 0.228 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
