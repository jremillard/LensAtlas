# Camera lens, 4 elements, 6.26 mm, f/3.4

- lens: US6762890B2/embodiment-3
- source: US6762890B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 3.4
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 3 aspheric surfaces. The focal length is 6.26 mm at f/3.4, with a half field of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.787 | 0.6 | 1.56865 / 58.6 | element 1, asphere |
| 2 | 3.4 | 0.45 | air | asphere |
| 3 | infinity | 0.9 | air | stop |
| 4 | 4.675 | 1.95 | 1.834 / 37.2 | element 2 |
| 5 | -4.675 | 0.576 | air |  |
| 6 | -3.392 | 0.5 | 1.84666 / 23.8 | element 3 |
| 7 | 7.127 | 0.216 | air |  |
| 8 | 59.243 | 1.8 | 1.69098 / 53 | element 4 |
| 9 | -3.062 | 6.02 | air | asphere |
| 10 | infinity | 1.3 | 1.5168 / 64.2 | plate |
| 11 | infinity | -0.0006584949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -24.8751 | 8.88268E-03 | -8.74691E-04 | 2.32983E-05 | 1.28404E-07 |
| 2 | 1.86308 | 8.44777E-03 | 3.01853E-04 | -2.29202E-07 | 1.29847E-08 |
| 9 | -0.979981 | -1.94599E-03 | -1.44249E-04 | 1.55436E-05 | -1.91172E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1 + K; 1 has been taken away here.
- The picture lies on the back of the cover glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
