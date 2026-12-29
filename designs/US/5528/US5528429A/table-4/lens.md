# Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 9.02

- lens: US5528429A/table-4
- source: US5528429A
- example: Table 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 102.1
- f_number: 3.62 to 9.02
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 5 aspheric surfaces. The focal length is 39.3 to 102.1 mm at f/3.62
to 9.02. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.62 | not given | 1.5 | 15.221 | 7.641396 |
| 2 | 55 | 4.97 | not given | 7.505 | 9.216 | 21.78974 |
| 3 | 102.1 | 9.02 | not given | 14.647 | 2.074 | 64.177983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.31 | 1.5 | 1.80741 / 31.59 | element 1 |
| 2 | -34.946 | 1.5 | air |  |
| 3 | 40.812 | 2 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 92.711 | d4 | air |  |
| 5 | 22.815 | 2.5 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 18.596 | 3.865 | air | asphere |
| 7 | 223.647 | 4.9 | 1.51728 / 69.43 | element 4 |
| 8 | -14.626 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -25.824 | 2.733 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -21.854 | 4.371 | air | asphere |
| 12 | -14.698 | 1 | 1.67 / 57.07 | element 6 |
| 13 | -116.707 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.9 | 0 | 8.0817E-06 | 0 | 4.7524E-08 | 0 | -9.0286E-11 | 0 |
| 5 | -0.9 | 0 | -1.2769E-04 | 0 | -1.0537E-06 | 0 | 1.869E-09 | 0 |
| 6 | -0.9 | 0 | -1.0173E-04 | 0 | -1.4103E-06 | 0 | 2.4573E-08 | 0 |
| 10 | -0.9 | -4.6759E-04 | 2.4869E-04 | -4.1484E-05 | 4.4842E-06 | 7.5332E-08 | -4.5065E-08 | -4.2511E-10 |
| 11 | -0.9 | -4.1109E-04 | 1.445E-04 | -1.1422E-05 | -2.4553E-07 | 4.0954E-08 | 4.2801E-08 | -6.7605E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.5563E-12 | 0 | 4.0562E-15 | 0 | 0 | 0 | 0 |
| 5 | 7.1924E-11 | 0 | -1.5257E-12 | 0 | 0 | 0 | 0 |
| 6 | -2.1112E-10 | 0 | -1.6323E-12 | 0 | 6.5829E-16 | 0 | 5.8947E-17 |
| 10 | 3.3778E-10 | 7.9128E-12 | -2.0491E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 1.1349E-10 | 3.0611E-11 | -1.4557E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 102.1 | mm | 0.408 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
