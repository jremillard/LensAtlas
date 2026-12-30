# Zoom lens, 6 elements, 6.42 to 18.28 mm, f/2.85 to 5.14

- lens: US7453651B2/embodiment-13
- source: US7453651B2
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.28
- f_number: 2.85 to 5.14
- half_field_deg: 36.43 to 13.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 4 aspheric surfaces. The focal length is 6.42 to 18.28 mm at f/2.85 to 5.14, with
a half field of 36.43 to 13.57 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.42 | 2.85 | 36.43 | 16.04 | 9.33 | 0.481713 |
| 2 | 10.86 | 3.7 | 22.59 | 7.1 | 13.41 | 0.500591 |
| 3 | 18.28 | 5.14 | 13.57 | 1.85 | 20.27 | 0.489293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.208 | 0.73 | 1.85049 / 40.21 | element 1, asphere |
| 2 | 5.404 | 2.33 | air | asphere |
| 3 | 9.711 | 1.43 | 1.92286 / 20.88 | element 2 |
| 4 | 18.445 | d4 | air |  |
| 5 | 5.806 | 1.94 | 1.58313 / 59.46 | element 3, asphere |
| 6 | -15.871 | 1.45 | air | asphere |
| 7 | -53.573 | 0.6 | 2.0816 / 30.38 | element 4 |
| 8 | 6.738 | 1.2 | air |  |
| 9 | 12.846 | 1.57 | 1.51823 / 58.96 | element 5 |
| 10 | -6.398 | d10 | air |  |
| 11 | -6.102 | 0.85 | 1.80518 / 25.46 | element 6 |
| 12 | -7.64 | 1.5 | air |  |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.89468E-04 | -6.12117E-05 | 2.31844E-06 | -4.45043E-08 | 3.31752E-10 |
| 2 | 0 | 4.03454E-04 | -3.73667E-05 | -3.07454E-06 | 2.41761E-07 | -6.0402E-09 |
| 5 | 0 | -4.5625E-04 | 2.99762E-06 | -6.77079E-07 | 6.20121E-08 | 0 |
| 6 | 0 | 7.23928E-04 | -1.04112E-05 | 1.26609E-06 | -1.36888E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 10.86 | mm | 0.0434 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 18.28 | mm | 0.0731 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
