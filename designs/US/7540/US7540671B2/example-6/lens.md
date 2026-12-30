# Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.3

- lens: US7540671B2/example-6
- source: US7540671B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 9
- f_number: 2.8 to 5.3
- half_field_deg: 45.5 to 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 5 aspheric surfaces. The focal length is 3 to 9 mm at
f/2.8 to 5.3, with a half field of 45.5 to 15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 2.8 | 45.5 | 7.91 | 0.24 | 2.12 | 1.01 | 0.72689 |
| 2 | 5.2 | 3.7 | 25.7 | 3.24 | 2.88 | 2.25 | 1.07 | 0.727919 |
| 3 | 9 | 5.3 | 15.3 | 0.91 | 6.07 | 4.11 | 0.18 | 0.724712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -235.855 | 0.6 | 1.6935 / 53.21 | element 1 |
| 2 | 3.549 | 1.59 | air | asphere |
| 3 | 6.625 | 0.91 | 1.84666 / 23.78 | element 2 |
| 4 | 12.436 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.797 | 1.06 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -17.794 | 0.1 | air |  |
| 8 | 7.931 | 0.78 | 1.788 / 47.37 | element 4, asphere |
| 9 | -4.713 | 0.6 | 1.68893 / 31.07 | element 5 |
| 10 | 2.574 | d10 | air |  |
| 11 | 4.259 | 0.66 | 1.497 / 81.54 | element 6 |
| 12 | 6.233 | d12 | air | asphere |
| 13 | infinity | 0.79 | 1.7432 / 49.34 | element 7 |
| 14 | -8.029 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.565 | -1.29926E-04 | 1.0559E-04 | -7.93901E-06 | 2.72375E-07 |
| 6 | -0.137 | -1.31726E-03 | -1.41891E-04 | 6.88204E-05 | -1.74013E-05 |
| 8 | -1.367 | -1.60327E-03 | -1.35433E-04 | 0 | 0 |
| 12 | 0 | 1.7253E-03 | 2.23148E-05 | 0 | 0 |
| 14 | -14.842 | -1.74997E-04 | 2.64295E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 5.2 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
