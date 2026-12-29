# Camera lens, 10 elements, 54.999 mm, f/1

- lens: US5835286A/embodiment-9
- source: US5835286A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 54.999
- f_number: 1
- half_field_deg: 21.37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 54.999 mm at f/1,
with a half field of 21.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2573 | 10.5212 | 1.6968 / 55.53 | element 1 |
| 2 | 368.1818 | 0.1 | air |  |
| 3 | 60.428 | 9.0618 | 1.84666 / 23.88 | element 2, asphere |
| 4 | -153.2042 | 2.5652 | 1.75084 / 27.69 | element 3 |
| 5 | 26.2022 | 8.4106 | air |  |
| 6 | 437.3096 | 5.7093 | 1.7865 / 50 | element 4 |
| 7 | -56.8526 | 2.4 | 1.71736 / 29.51 | element 5 |
| 8 | 177.6033 | 2.9594 | air |  |
| 9 | infinity | 4.3418 | air | stop |
| 10 | -75.3357 | 2.4 | 1.65446 / 33.62 | element 6 |
| 11 | 37.7862 | 10.8944 | 1.7725 / 49.6 | element 7 |
| 12 | -77.6001 | 0.1 | air |  |
| 13 | 55.9662 | 7.3497 | 1.7725 / 49.6 | element 8 |
| 14 | -497.9182 | 9.7991 | air | asphere |
| 15 | 74.8443 | 9.1592 | 1.7725 / 49.6 | element 9 |
| 16 | -1127.1015 | 5.9744 | air | asphere |
| 17 | -33.6884 | 2.4 | 1.58921 / 41.08 | element 10 |
| 18 | 456.6253 | 7.00499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.9205E-06 | -8.2092E-10 | -6.123E-13 | 4.8248E-16 |
| 14 | 0 | -4.3635E-06 | 1.9076E-09 | -3.1197E-12 | 5.2124E-15 |
| 16 | 0 | 7.62E-06 | -3.275E-09 | 1.3957E-11 | 9.5406E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.999 | mm | 0.22 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
