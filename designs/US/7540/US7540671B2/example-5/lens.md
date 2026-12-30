# Zoom lens, 7 elements, 4.7 to 13 mm, f/2.8 to 5.1

- lens: US7540671B2/example-5
- source: US7540671B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 13
- f_number: 2.8 to 5.1
- half_field_deg: 30.3 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.7 to 13 mm at
f/2.8 to 5.1, with a half field of 30.3 to 10.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | 30.3 | 5.47 | 0.74 | 0.74 | 0.711711 |
| 2 | 7.6 | 3.8 | 18.1 | 2.88 | 0.35 | 3.72 | 0.663934 |
| 3 | 13 | 5.1 | 10.7 | 0.18 | 1.39 | 5.38 | 0.652256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.253 | 0.6 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 4.141 | 0.96 | 1.68893 / 31.07 | element 2 |
| 3 | 12.214 | d3 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 9.919 | 0.68 | 1.497 / 81.54 | element 3, asphere |
| 6 | -11.002 | 0.1 | air |  |
| 7 | 3.141 | 1.33 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -6.83 | 0.62 | 1.68893 / 31.07 | element 5 |
| 9 | 3.671 | d9 | air | asphere |
| 10 | 11.08 | 1.06 | 1.68893 / 31.07 | element 6 |
| 11 | 3.943 | d11 | air | asphere |
| 12 | -13.947 | 1.11 | 1.68893 / 31.07 | element 7 |
| 13 | -4.584 | 1.69 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 19.399 | -9.52491E-04 | 4.99E-05 | 1.01862E-05 |
| 3 | -14.812 | -8.97149E-04 | 4.01691E-06 | 1.68687E-05 |
| 5 | 19.348 | -4.82828E-03 | 8.06209E-04 | -1.99532E-04 |
| 7 | -1.011 | 7.4748E-03 | -2.60867E-04 | 8.69323E-05 |
| 9 | -9.73 | 3.9118E-02 | -4.30584E-03 | 1.54137E-03 |
| 11 | -5.28 | 1.20789E-02 | -8.05017E-04 | 1.88007E-06 |
| 13 | -1.512 | 1.20543E-04 | -1.73187E-04 | 5.42052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
