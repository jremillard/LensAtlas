# Camera lens, 10 elements, 55.598 mm, f/1.45

- lens: US5835286A/embodiment-12
- source: US5835286A
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.598
- f_number: 1.45
- half_field_deg: 21.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 55.598 mm at
f/1.45, with a half field of 21.41 degrees.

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
- Half field: 21.41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.8923 | 13.4115 | 1.801 / 34.97 | element 1, asphere |
| 2 | 33.7638 | 1.0069 | air |  |
| 3 | 34.6422 | 3.5918 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 55.5433 | 3.604 | air |  |
| 5 | -186.6792 | 2.2 | 1.65446 / 33.62 | element 3 |
| 6 | 36.5777 | 1.3487 | air |  |
| 7 | 51.7512 | 1.5 | 1.80349 / 30.4 | element 4 |
| 8 | 25.4513 | 9.1286 | 1.741 / 52.65 | element 5 |
| 9 | -699.6302 | 2.0349 | air |  |
| 10 | infinity | 1.5375 | air | stop |
| 11 | 57.2625 | 2.2 | 1.60562 / 43.72 | element 6 |
| 12 | 51.4242 | 8.299 | 1.7865 / 50 | element 7 |
| 13 | -53.5147 | 0.1 | air | asphere |
| 14 | -89.5098 | 6.2876 | 1.62045 / 38.12 | element 8 |
| 15 | 77.9014 | 2.449 | air |  |
| 16 | 260.1861 | 4.6745 | 1.7725 / 49.6 | element 9 |
| 17 | -83.4404 | 17.4151 | air |  |
| 18 | -23.1373 | 2.2 | 1.48749 / 70.21 | element 10 |
| 19 | -107.5731 | 7.008199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.445E-07 | 1.5845E-09 | -2.041E-12 | 2.8871E-15 |
| 3 | 0 | -4.8613E-06 | -1.0716E-08 | 7.9582E-12 | -2.8519E-14 |
| 13 | 0 | -2.7516E-07 | -7.9712E-10 | -5.0797E-12 | 9.8257E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.598 | mm | 0.222 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
