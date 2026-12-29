# Zoom lens, 6 elements, 39.1 to 116.4 mm, f/3.62 to 10.39

- lens: US5528429A/table-7
- source: US5528429A
- example: Table 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 116.4
- f_number: 3.62 to 10.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 4 aspheric surfaces. The focal length is 39.1 to 116.4 mm at f/3.62
to 10.39. The table gives 3 positions.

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
| 1 | 39.1 | 3.62 | not given | 1.5 | 13.749 | 9.136625 |
| 2 | 55 | 5.01 | not given | 6.497 | 8.752 | 22.12481 |
| 3 | 116.4 | 10.39 | not given | 13.175 | 2.074 | 72.223045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.326 | 1.5 | 1.834 / 37.05 | element 1 |
| 2 | -32.356 | 1 | air |  |
| 3 | -84.42 | 2 | 1.5168 / 64.2 | element 2 |
| 4 | -18.39 | d4 | air |  |
| 5 | 19.799 | 2.5 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 17.489 | 4.67 | air | asphere |
| 7 | 109.536 | 4.9 | 1.51728 / 69.43 | element 4 |
| 8 | -17.288 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -44.226 | 2.5 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -23.061 | 3.96 | air | asphere |
| 12 | -12.62 | 1 | 1.801 / 46.54 | element 6 |
| 13 | -101.086 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.9 | 0 | -9.6293E-05 | 0 | -1.079E-06 | 0 | 6.6237E-10 | 0 |
| 6 | -0.9 | 0 | -8.5071E-05 | 0 | -1.7248E-06 | 0 | 2.3658E-08 | 0 |
| 10 | -0.9 | -4.8004E-04 | 2.4423E-04 | -4.1952E-05 | 4.4991E-06 | 7.8986E-08 | -4.4782E-08 | -4.2511E-10 |
| 11 | -0.9 | -4.4519E-04 | 1.3367E-04 | -1.1881E-05 | -2.5451E-07 | 4.0874E-08 | 4.2209E-08 | -6.8161E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | 6.2309E-11 | 0 | -1.5821E-12 | 0 | 0 | 0 | 0 |
| 6 | -2.1055E-10 | 0 | -1.6128E-12 | 0 | 6.5829E-16 | 0 | 5.8947E-17 |
| 10 | 3.3847E-10 | 7.9128E-12 | -2.036E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 1.1361E-10 | 3.0611E-11 | -1.429E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
