# Camera lens, 10 elements, 55 mm, f/1

- lens: US5835286A/embodiment-11
- source: US5835286A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 1
- half_field_deg: 20.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 55 mm at f/1, with
a half field of 20.94 degrees.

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
- Half field: 20.94 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.3044 | 7.6187 | 1.6968 / 55.53 | element 1 |
| 2 | 167.343 | 0.1 | air |  |
| 3 | 54.768 | 7.4012 | 1.80518 / 25.43 | element 2, asphere |
| 4 | 282.173 | 0.3 | air |  |
| 5 | 177.7464 | 2.6 | 1.6668 / 33.04 | element 3 |
| 6 | 29.5115 | 3.79 | air |  |
| 7 | 43.5557 | 8.5932 | 1.7725 / 49.6 | element 4 |
| 8 | -680.9226 | 2.6 | 1.71736 / 29.51 | element 5 |
| 9 | 31.4802 | 7.5627 | air |  |
| 10 | infinity | 4.9384 | air | stop |
| 11 | -55.2618 | 2.2028 | 1.6668 / 33.04 | element 6 |
| 12 | 37.2189 | 12.1948 | 1.7725 / 49.6 | element 7 |
| 13 | -58.266 | 0.1 | air |  |
| 14 | 50.1138 | 15.9262 | 1.7725 / 49.6 | element 8 |
| 15 | -100.1202 | 2.3273 | air | asphere |
| 16 | -430.8372 | 20.5787 | 1.7725 / 49.6 | element 9 |
| 17 | -120.5135 | 4.0206 | air | asphere |
| 18 | -40.5468 | 2.6 | 1.6668 / 33.04 | element 10 |
| 19 | 383.8452 | 7.006684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.0893E-07 | -7.2352E-10 | 1.5898E-13 | -2.264E-16 |
| 15 | 0 | -1.7092E-06 | -2.6621E-10 | 2.4384E-12 | 2.3184E-16 |
| 17 | 0 | 7.8445E-06 | -1.8394E-09 | 1.694E-11 | 9.7284E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
