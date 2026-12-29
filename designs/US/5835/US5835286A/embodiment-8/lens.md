# Camera lens, 9 elements, 55 mm, f/0.98

- lens: US5835286A/embodiment-8
- source: US5835286A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 0.98
- half_field_deg: 21.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 9 elements and 3 aspheric surfaces. The focal length is 55 mm at f/0.98,
with a half field of 21.64 degrees.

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
- Half field: 21.64 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7316 | 10.9029 | 1.7725 / 49.6 | element 1 |
| 2 | 203.2469 | 2.9986 | air |  |
| 3 | 48.583 | 8.7861 | 1.74077 / 27.79 | element 2, asphere |
| 4 | 23.9871 | 10.7579 | air |  |
| 5 | -104.8031 | 2.4 | 1.60342 / 38.01 | element 3 |
| 6 | 30.3023 | 9.8 | 1.7725 / 49.6 | element 4 |
| 7 | -299.2414 | 1.5 | air |  |
| 8 | infinity | 4.1709 | air | stop |
| 9 | -79.2846 | 2.4 | 1.65446 / 33.62 | element 5 |
| 10 | 38.0304 | 9.836 | 1.7725 / 49.6 | element 6 |
| 11 | -90.4049 | 0.5 | air |  |
| 12 | 46.7892 | 7.377 | 1.7725 / 49.6 | element 7 |
| 13 | -556.082 | 5.9994 | air | asphere |
| 14 | 127.9066 | 8.6543 | 1.788 / 47.38 | element 8 |
| 15 | 22213.411 | 5.7342 | air | asphere |
| 16 | -35.7596 | 2.4 | 1.5569 / 48.55 | element 9 |
| 17 | 679.564 | 6.982656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0307E-06 | -1.1829E-09 | -1.7579E-12 | 9.666E-16 |
| 13 | 0 | -4.0644E-06 | 1.1557E-09 | 4.9239E-13 | 2.6701E-15 |
| 15 | 0 | 1.0679E-05 | -1.0148E-08 | 5.5799E-11 | -5.8334E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
