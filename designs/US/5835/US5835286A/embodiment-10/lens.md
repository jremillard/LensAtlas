# Camera lens, 10 elements, 55 mm, f/1

- lens: US5835286A/embodiment-10
- source: US5835286A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 1
- half_field_deg: 21.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 55 mm at f/1, with
a half field of 21.34 degrees.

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
- Half field: 21.34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.1179 | 10.9176 | 1.6968 / 55.53 | element 1 |
| 2 | 301.949 | 0.1 | air |  |
| 3 | 56.3954 | 8.8298 | 1.84666 / 23.88 | element 2, asphere |
| 4 | -184.3264 | 2.4 | 1.7552 / 27.51 | element 3 |
| 5 | 25.1449 | 10.5528 | air |  |
| 6 | -112.2739 | 2.4 | 1.6668 / 33.04 | element 4 |
| 7 | 30.6778 | 9.8 | 1.7725 / 49.6 | element 5 |
| 8 | -265.6339 | 1.2313 | air |  |
| 9 | infinity | 3.9422 | air | stop |
| 10 | -98.7282 | 2.4 | 1.65446 / 33.62 | element 6 |
| 11 | 50.5378 | 8.8278 | 1.7725 / 49.6 | element 7 |
| 12 | -91.0692 | 0.1 | air |  |
| 13 | 50.8728 | 6.8935 | 1.7725 / 49.6 | element 8 |
| 14 | -1151.313 | 9.7788 | air | asphere |
| 15 | 83.7471 | 7.8372 | 1.7725 / 49.6 | element 9 |
| 16 | 1740.4237 | 6.0231 | air | asphere |
| 17 | -33.778 | 2.4 | 1.58921 / 41.08 | element 10 |
| 18 | 1443.2031 | 6.991157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.8172E-06 | -8.8412E-10 | -7.3022E-13 | 4.2697E-16 |
| 14 | 0 | -4.2488E-06 | 1.7953E-09 | -3.8059E-12 | 6.7781E-15 |
| 16 | 0 | 8.4055E-06 | -1.1207E-09 | 1.5575E-11 | 1.8379E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
