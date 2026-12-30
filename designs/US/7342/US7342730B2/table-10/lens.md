# Zoom lens, 12 elements, 4.14 to 32.04 mm, f/2.87 to 4.16

- lens: US7342730B2/table-10
- source: US7342730B2
- example: Table 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 32.04
- f_number: 2.87 to 4.16
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens optical system". It has 12
elements and 4 aspheric surfaces. The focal length is 4.14 to 32.04 mm at f/2.87 to 4.16, with a
half field of 43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.87 | 43 | 1.502 | 17.624 | 1 | 3.035 | 2.398 | 1.096462 |
| 2 | 11.5 | 3.2 | not given | 16.013 | 5.282 | 2.435 | 3.219 | 6.777 | 1.104083 |
| 3 | 32.04 | 4.16 | not given | 31.946 | 1.5 | 2.129 | 16.279 | 3.715 | 1.118543 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.011 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.71 | 6.05 | 1.744 / 44.8 | element 2 |
| 3 | 150.806 | d3 | air |  |
| 4 | 37.052 | 0.9 | 1.883 / 41 | element 3 |
| 5 | 8.516 | 3.34 | air |  |
| 6 | 226.406 | 1.32 | 1.805 / 40.7 | element 4 |
| 7 | 7.407 | 2.22 | air | asphere |
| 8 | 13.788 | 3.19 | 1.84666 / 23.8 | element 5 |
| 9 | -19.296 | 0.69 | air |  |
| 10 | -13.131 | 0.8 | 1.883 / 41 | element 6 |
| 11 | -192.699 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 7.807 | 2.77 | 1.58289 / 58.9 | element 7, asphere |
| 14 | -66.067 | 0.1 | air | asphere |
| 15 | 8.534 | 2.09 | 1.497 / 81.6 | element 8 |
| 16 | 17.439 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 5.357 | 0.67 | air |  |
| 18 | 9.96 | 2 | 1.48749 / 70.4 | element 10 |
| 19 | -60.622 | d19 | air |  |
| 20 | -307.699 | 1.5 | 1.51503 / 63 | element 11 |
| 21 | -53.481 | d21 | air | asphere |
| 22 | 10.632 | 1.98 | 1.48749 / 70.4 | element 12 |
| 23 | 23.583 | d23 | air |  |
| 24 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -2.24018E-05 | -2.12428E-06 | 2.72297E-08 | -1.84796E-10 |
| 13 | -1 | 2.23437E-05 | -5.44296E-06 | 7.08038E-08 | -5.5664E-09 |
| 14 | -1 | -1.26217E-05 | -4.78212E-06 | -1.14776E-07 | 4.28178E-10 |
| 21 | -1 | 1.47388E-04 | -1.15874E-05 | 1.0686E-06 | -5.19872E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | lens table of Table 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 32.04 | mm | 0.128 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
