# Zoom lens, 9 elements, 5.97 to 21.15 mm, f/3.64 to 5.44

- lens: US7557839B2/table-1
- source: US7557839B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 21.15
- f_number: 3.64 to 5.44
- half_field_deg: 39.16 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Limited from the patent "Electronic imaging device and mobile terminal
including the electronic imaging device". It has 9 elements and 3 aspheric surfaces. The focal
length is 5.97 to 21.15 mm at f/3.64 to 5.44, with a half field of 39.16 to 12.45 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 3.64 | 39.16 | 20.319 | 3.689 | 4.352 | 1.001604 |
| 2 | 11.253 | 4.85 | not given | 7.783 | 9.908 | 4.692 | 1.003071 |
| 3 | 21.15 | 5.44 | 12.45 | 1.947 | 23.459 | 2.926 | 1.006495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.071 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 9.127 | 1.65 | air |  |
| 3 | 14.907 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.003 | 2.64 | air |  |
| 5 | 12.178 | 3.42 | 1.80518 / 25.46 | element 3 |
| 6 | -177.17 | 1 | 1.834 / 37.34 | element 4 |
| 7 | 36.115 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 9.325 | 1.96 | 1.8042 / 46.5 | element 5, asphere |
| 10 | 958.837 | 0.81 | air |  |
| 11 | 14.266 | 1.69 | 1.84666 / 23.78 | element 6 |
| 12 | 5 | 2.58 | 1.691 / 54.7 | element 7 |
| 13 | 6.522 | 0.55 | air |  |
| 14 | 31.124 | 1.49 | 1.48749 / 70.44 | element 8 |
| 15 | -28.355 | d15 | air | asphere |
| 16 | 21.273 | 2.06 | 1.5168 / 64.2 | element 9, asphere |
| 17 | -50.734 | d17 | air |  |
| 18 | infinity | 1.43 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.74941E-04 | -5.96021E-06 | 1.3088E-07 | -9.13094E-09 | 2.46942E-10 | -8.17608E-12 | 1.91779E-13 |
| 9 | 0 | -1.19782E-04 | -8.77949E-07 | 3.16974E-08 | -2.60476E-09 | 0 | 0 | 0 |
| 15 | 0 | 1.11643E-04 | 1.9195E-07 | -1.92037E-08 | 9.51534E-08 | 0 | 0 | 0 |
| 16 | 0 | 7.18417E-06 | 2.144E-06 | -8.28991E-08 | 1.44842E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -2.16482E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 11.253 | mm | 0.045 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 21.15 | mm | 0.0846 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent uses a small diaphragm (diameter 4.70) from the short end to the mean focal
  length, at f/3.64 to 4.85, and a large one (diameter 6.40) from there to the long end, at f/3.57
  to 5.44. At position 2 the lens is therefore f/4.85 or f/3.57. The heading of Table 1 prints 4.55
  in place of 4.85.
