# Zoom lens for a video or digital camera, 13 elements, 4.4 to 30 mm, f/3.5 to 4.5

- lens: US6867925B1/example-3
- source: US6867925B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 30
- f_number: 3.5 to 4.5
- half_field_deg: 40 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Konica for a small image sensor, with a half field of 40 degrees at the
short end. Four groups, the first positive and the second negative. 13 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.5 | 40 | 0.5 | 33.48 | 6.38 | 0.0022 |
| 2 | 11.5 | 4.2 | 17 | 10.72 | 13.17 | 12.13 | 0.0008 |
| 3 | 30 | 4.5 | 6.5 | 21.41 | 3.5 | 19.57 | -0.0083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.559 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 31.612 | 3.8 | 1.69680 / 55.5 | element 2 |
| 3 | 218.389 | 0.2 | air |  |
| 4 | 32.697 | 2.5 | 1.60311 / 60.7 | element 3 |
| 5 | 80.198 | d5 | air |  |
| 6 | 42.769 | 0.6 | 1.72916 / 54.7 | element 4 |
| 7 | 7.997 | 3.2 | air |  |
| 8 | 39.612 | 0.6 | 1.69680 / 55.5 | element 5 |
| 9 | 11.087 | 2 | air |  |
| 10 | -144.82 | 0.6 | 1.69680 / 55.5 | element 6 |
| 11 | 17.423 | 1.5 | air |  |
| 12 | 15.586 | 2.2 | 1.80518 / 25.4 | element 7 |
| 13 | 94.751 | d13 | air |  |
| 14 | 15.986 | 3 | 1.69350 / 53.2 | element 8 |
| 15 | -57.121 | 0.2 | air | asphere |
| 16 | 12.1 | 3.6 | 1.69680 / 55.5 | element 9 |
| 17 | -15.584 | 0.6 | 1.83400 / 37.2 | element 10 |
| 18 | 12.324 | 1.5 | air |  |
| 19 | 26.266 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | 11.35 | 1 | air |  |
| 21 | 50.812 | 2 | 1.48749 / 70.2 | element 12 |
| 22 | -15.132 | 3.5 | air |  |
| 23 | 19.412 | 1.8 | 1.48749 / 70.2 | element 13 |
| 24 | -108.863 | d24 | air |  |
| 25 | infinity | 1.75 | 1.54880 / 67.0 | filter or cover plate |
| 26 | infinity | 0.2 | air |  |
| 27 | infinity | 1.75 | 1.51633 / 64.1 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -10.129 | 3.0018E-05 | 5.724E-07 | -2.0695E-08 | 1.5949E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameter (4.2, 4.2, 6.1 mm at the three positions), but no distance. Surface 14, the first one
  behind it, stands for it here.
- A8 of surface 15 is printed with the name A9.
- The image lies on the last surface of the table, the back of the second filter plate, within 0.01
  mm. A cover plate and a filter stand in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
