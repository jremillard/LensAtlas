# Zoom lens, 7 elements, 39.1 to 116.4 mm, f/3.62 to 10.07

- lens: US5528429A/table-6
- source: US5528429A
- example: Table 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 116.4
- f_number: 3.62 to 10.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 7 elements and 5 aspheric surfaces. The focal length is 39.1 to 116.4 mm at f/3.62
to 10.07. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.62 | not given | 1.5 | 11.848 | 5.883359 |
| 2 | 55 | 4.95 | not given | 5.626 | 7.722 | 16.959039 |
| 3 | 116.4 | 10.07 | not given | 11.274 | 2.074 | 59.589528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.094 | 1.5 | 1.8075 / 35.43 | element 1 |
| 2 | -31.747 | 1 | air |  |
| 3 | -324.726 | 2 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -17.54 | d4 | air |  |
| 5 | 18.4 | 2.5 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 16.017 | 4.302 | air | asphere |
| 7 | 210.839 | 4.9 | 1.5168 / 64.2 | element 4 |
| 8 | -16.613 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -42.608 | 2.7 | 1.6206 / 38.26 | element 5, asphere |
| 11 | -17.935 | 2.302 | air | asphere |
| 12 | -16.442 | 1.5 | 1.7725 / 49.77 | element 6 |
| 13 | -114.675 | 3.7 | air |  |
| 14 | -14.598 | 1.8 | 1.7725 / 49.77 | element 7 |
| 15 | -33.373 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.9 | 0 | -5.5979E-06 | 0 | 5.9183E-08 | 0 | -1.2537E-09 | 0 |
| 5 | -0.9 | 0 | -9.8155E-05 | 0 | -1.0422E-06 | 0 | 1.0279E-09 | 0 |
| 6 | -0.9 | 0 | -8.8888E-05 | 0 | -1.7112E-06 | 0 | 2.3555E-08 | 0 |
| 10 | -0.9 | 9.0026E-05 | 5.6438E-06 | 2.3499E-07 | 1.7749E-09 | -1.1063E-09 | -1.8141E-10 | 0 |
| 11 | -0.9 | 5.3323E-05 | 3.4115E-07 | -2.0566E-08 | -4.5581E-09 | -4.2636E-10 | -2.3354E-09 | -3.863E-11 |

| surface | A10 | A12 | A14 | A15 | A16 |
|---|---|---|---|---|---|
| 3 | -2.0077E-12 | 9.222E-14 | 0 | 0 | 0 |
| 5 | 6.5717E-11 | -1.558E-12 | 0 | 0 | 0 |
| 6 | -2.1244E-10 | -1.626E-12 | 6.5829E-16 | 1.0109E-16 | 5.8947E-17 |
| 10 | -2.0996E-12 | -1.6717E-14 | 0 | 0 | 0 |
| 11 | 7.1526E-12 | 2.7829E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
