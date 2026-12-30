# Camera lens, 8 elements, 50.5 mm, f/1.46

- lens: US5835286A/embodiment-6
- source: US5835286A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.5
- f_number: 1.46
- half_field_deg: 23.19
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 8 elements and 3 aspheric surfaces. The focal length is 50.5 mm at f/1.46,
with a half field of 23.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.4148 | 1.8 | 1.56138 / 45.18 | element 1, asphere |
| 2 | 30.813 | 0.1 | air |  |
| 3 | 26.0954 | 14.7864 | 1.8044 / 39.58 | element 2 |
| 4 | 26.8226 | 1.8765 | air | asphere |
| 5 | 41.4971 | 1.8 | 1.801 / 34.97 | element 3 |
| 6 | 16.4341 | 9.2949 | 1.6779 / 55.33 | element 4 |
| 7 | 2305.3043 | 1.998 | air |  |
| 8 | infinity | 3.0729 | air | stop |
| 9 | -84.1437 | 1.8 | 1.63636 / 35.37 | element 5 |
| 10 | 26.4346 | 6.2612 | 1.7725 / 49.6 | element 6 |
| 11 | -1371.283 | 0.1 | air |  |
| 12 | 79.493 | 6.0942 | 1.788 / 47.38 | element 7 |
| 13 | -49.8061 | 22.2158 | air | asphere |
| 14 | -20.5542 | 1.8 | 1.48749 / 70.21 | element 8 |
| 15 | -106.7565 | 7.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.1318E-06 | -2.772E-09 | 4.692E-13 | -1.3163E-15 |
| 4 | 0 | -7.9524E-07 | 1.2992E-08 | -5.0088E-11 | 2.1119E-13 |
| 13 | 0 | -6.8955E-07 | 3.525E-09 | -3.3959E-11 | 6.9315E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.5 | mm | 0.202 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 7.06 | mm | 0.303 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the coefficient G of surface 4 is printed 0.50088 x 10^-10 and taken with a
  minus sign. With it light on the axis meets within 0.04 mm, with the printed sign within 2 mm. No
  other change of one term does that.
- The patent prints the ratio of the image distance to the focal length, 0.1398: 7.060. The table
  gives 7.053.
- For an object at 0.5 m the spaces after surfaces 11 and 13 are 1.927 and 21.707.
- The table was read by an AI from the text of the patent and traced before it was taken.
