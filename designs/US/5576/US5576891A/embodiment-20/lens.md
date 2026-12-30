# Zoom lens, 7 elements, 39.136 to 101.782 mm, f/4.6

- lens: US5576891A/embodiment-20
- source: US5576891A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.136 to 101.782
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.136 to 101.782 mm at f/4.6, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.136 | 4.6 | 28.4 | 15.94 | 7.023668 |
| 2 | 63.133 | not given | not given | 7.64 | 30.781759 |
| 3 | 101.782 | not given | 12 | 2.5 | 69.069942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.695 | 2.14 | 1.56732 / 42.84 | element 1 |
| 2 | 31.512 | 1.62 | air |  |
| 3 | -17.339 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 15.75 | 0.1 | air |  |
| 5 | 15.429 | 3.94 | 1.58913 / 61.25 | element 3 |
| 6 | -19.859 | 1.47 | air |  |
| 7 | 67.647 | 3.15 | 1.58313 / 59.46 | element 4, asphere |
| 8 | -18.708 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -59.339 | 2.93 | 1.70154 / 41.15 | element 5 |
| 11 | -20.945 | 2.98 | air | asphere |
| 12 | -15.666 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -278.538 | 3 | air |  |
| 14 | -19.901 | 1.8 | 1.5168 / 64.2 | element 7 |
| 15 | -44.145 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 10.33254 | -2.6319E-05 | 1.97929E-07 | -8.64119E-09 | 5.72528E-11 |
| 11 | 0.27444 | -4.97409E-06 | 1.1488E-08 | -6.75621E-10 | 1.97041E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.136 | mm | 0.157 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 63.133 | mm | 0.253 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 101.782 | mm | 0.407 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
