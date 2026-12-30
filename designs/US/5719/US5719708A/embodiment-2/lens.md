# Zoom lens, 13 elements, 8.994 to 71.51 mm, f/2

- lens: US5719708A/embodiment-2
- source: US5719708A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.994 to 71.51
- f_number: 2
- half_field_deg: 25.63 to 3.31
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
4 aspheric surfaces. The focal length is 8.994 to 71.51 mm at f/2, with a half field of 25.63 to
3.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 8.994 | 2 | 25.63 | 1.5 | 32.4969 | 8.6539 | 9.432211 |
| 2 | 25.562 | 2 | 8.84 | 19.176 | 14.8189 | 5.2209 | 12.868376 |
| 3 | 71.508 | 2 | 3.31 | 31.9687 | 2.0017 | 9.4008 | 8.694032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.7632 | 1.8 | 1.85504 / 23.78 | element 1 |
| 2 | 39.9288 | 5.3 | 1.6052 / 65.48 | element 2 |
| 3 | -342.5121 | 0.1 | air |  |
| 4 | 36.3601 | 3.8 | 1.4572 / 90.31 | element 3 |
| 5 | 110.0863 | d5 | air |  |
| 6 | 62.3452 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 13.8384 | 4.4 | air |  |
| 8 | -20.7967 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 16.5809 | 0.2 | air |  |
| 10 | 14.0319 | 2.4 | 1.84281 / 21 | element 6, asphere |
| 11 | 27.1111 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 15.5365 | 1.8 | 1.62032 / 63.39 | element 7, asphere |
| 14 | 375.2226 | 0.1 | air |  |
| 15 | 10.9958 | 2.8 | 1.6052 / 65.48 | element 8 |
| 16 | 47.2402 | 0.9399 | air |  |
| 17 | 87.5857 | 0.8 | 1.65258 | element 9 |
| 18 | 8.6354 | d18 | air |  |
| 19 | 28.6587 | 2.0585 | 1.65425 / 58.52 | element 10, asphere |
| 20 | 12074.835 | 0.8 | 1.63004 / 35.7 | element 11 |
| 21 | 23.7854 | 0.1 | air |  |
| 22 | 14.9214 | 5.8256 | 1.62032 / 63.39 | element 12 |
| 23 | -25.8534 | 0.1 | air |  |
| 24 | 16.5497 | 1.8 | 1.63004 / 35.7 | element 13 |
| 25 | 11.4178 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -7.3387E-05 | -2.9033E-08 | 5.7428E-09 |
| 11 | 0 | -5.3619E-05 | 1.3503E-07 | 8.0688E-09 |
| 13 | 0 | -2.2486E-05 | -4.2657E-08 | 4.8546E-10 |
| 19 | 0 | -1.0085E-04 | -2.2825E-07 | -3.6735E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.994 | mm | 0.036 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25.562 | mm | 0.102 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 71.508 | mm | 0.36 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the exponent of A8 at surface 10 without its minus sign, a fault of
  the text. It is read as negative.
- The patent also prints a last space D3' for each position, for an object at a finite distance. The
  spaces here are for an object at infinity.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
