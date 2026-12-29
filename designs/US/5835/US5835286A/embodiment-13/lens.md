# Camera lens, 10 elements, 60 mm, f/1.09

- lens: US5835286A/embodiment-13
- source: US5835286A
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 1.09
- half_field_deg: 19.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 60 mm at f/1.09,
with a half field of 19.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.1841 | 13.1942 | 1.6968 / 55.53 | element 1 |
| 2 | 205.1956 | 0.1 | air |  |
| 3 | 59.2225 | 6.699 | 1.80518 / 25.43 | element 2, asphere |
| 4 | 321.1775 | 0.3 | air |  |
| 5 | 235.9322 | 2.5 | 1.6668 / 33.04 | element 3 |
| 6 | 30.7841 | 3.5294 | air |  |
| 7 | 46.8064 | 9.4561 | 1.7725 / 49.6 | element 4 |
| 8 | 8767.7449 | 3.607 | 1.71736 / 29.51 | element 5 |
| 9 | 33.0015 | 9.9244 | air |  |
| 10 | infinity | 4.5111 | air | stop |
| 11 | -58.6462 | 2.2028 | 1.6668 / 33.04 | element 6 |
| 12 | 40.4172 | 10.3131 | 1.7725 / 49.6 | element 7 |
| 13 | -59.4413 | 2.0283 | air |  |
| 14 | 53.6221 | 15.8144 | 1.7725 / 49.6 | element 8 |
| 15 | -103.9741 | 3.2433 | air | asphere |
| 16 | -1219.5299 | 20.5787 | 1.7725 / 49.6 | element 9 |
| 17 | -143.931 | 4.1892 | air | asphere |
| 18 | -40.4277 | 2.5 | 1.6668 / 33.04 | element 10 |
| 19 | 550.9271 | 7.00252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.5225E-07 | -5.676E-10 | 1.4992E-13 | -1.6259E-16 |
| 15 | 0 | -1.7723E-06 | 8.2692E-11 | 2.3793E-12 | -8.3789E-16 |
| 17 | 0 | 6.8896E-06 | -3.9892E-10 | 9.329E-12 | 9.1916E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
