# Zoom lens, 8 elements, 27.8 to 97 mm, f/4.6 to 10.2

- lens: US6025960A/lens-table-2
- source: US6025960A
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.8 to 97
- f_number: 4.6 to 10.2
- half_field_deg: 31.5 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 27.8 to 97 mm at f/4.6 to 10.2, with a half field of
31.5 to 10 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 27.8 | 4.6 | 31.5 | 2.0605 | 11.9074 | 6.179911 |
| 2 | 52 | 6.85 | 18 | 8.1501 | 5.3395 | 24.051312 |
| 3 | 97 | 10.2 | 10 | 11.8371 | 1.0667 | 56.725281 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.8047 | 1.5186 | 1.84666 / 23.78 | element 1 |
| 2 | -144.4699 | 0.3097 | air |  |
| 3 | 17.9849 | 2.8109 | 1.51823 / 58.9 | element 2 |
| 4 | -85.1026 | d4 | air |  |
| 5 | -14.9466 | 1.1656 | 1.697 / 48.53 | element 3 |
| 6 | 19.0291 | 1.6063 | 1.78472 / 25.68 | element 4 |
| 7 | -116.7181 | 1.1472 | air |  |
| 8 | infinity | 2.0352 | air | stop |
| 9 | 19.8823 | 1.3056 | 1.78472 / 25.68 | element 5 |
| 10 | 10.3368 | 3.8241 | 1.63246 / 63.81 | element 6 |
| 11 | -16.4492 | d11 | air | asphere |
| 12 | -15.666 | 2.7307 | 1.71736 / 29.51 | element 7, asphere |
| 13 | -12.5066 | 0.808 | air |  |
| 14 | -11.4608 | 1.225 | 1.63246 / 63.81 | element 8 |
| 15 | 65.7821 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.324 | 8.6695E-05 | -2.0296E-08 | -3.1135E-09 | 2.8285E-11 |
| 12 | 0.4419 | 7.5982E-05 | 3.7884E-08 | 2.3063E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.8 | mm | 0.111 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
