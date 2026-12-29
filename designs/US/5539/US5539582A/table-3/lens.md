# Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2

- lens: US5539582A/table-3
- source: US5539582A
- example: Table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.8
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 36 to 101.8 mm at f/4.1 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 17.193 | 6.125 | 11.996 | 12.616766 |
| 2 | 60.6 | 5.9 | not given | 7.79 | 6.125 | 5.688 | 34.325762 |
| 3 | 101.8 | 8.2 | not given | 2.101 | 1.125 | 2.5 | 64.201412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 298.861 | 1.449 | 1.72 / 50.31 | element 1 |
| 2 | 17.923 | 1.59 | air |  |
| 3 | 19.377 | 5.5 | 1.66446 / 35.84 | element 2 |
| 4 | 70.592 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 14.401 | 3.713 | 1.62041 / 60.29 | element 3, asphere |
| 7 | -503.36 | 1.209 | air | asphere |
| 8 | -59.475 | 4.251 | 1.84666 / 23.82 | element 4 |
| 9 | 16.422 | 0.55 | air |  |
| 10 | 25.229 | 3.754 | 1.68893 / 31.16 | element 5 |
| 11 | -21.86 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -57.921 | 3.5 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -18.939 | 2.902 | air |  |
| 15 | -11.752 | 1.56 | 1.72 / 52.14 | element 7 |
| 16 | -171.924 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -8.0644E-06 | 3.1161E-07 | -1.0303E-08 | 1.3163E-10 | -1.1772E-12 |
| 7 | 0 | 2.9256E-05 | 1.6918E-07 | -4.8913E-09 | -9.0163E-12 | -1.9732E-14 |
| 13 | 0 | 4.2605E-05 | -1.354E-07 | 7.1363E-09 | -3.5864E-11 | 5.9236E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
