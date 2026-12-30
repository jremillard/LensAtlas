# Zoom lens, 8 elements, 39.145 to 121.275 mm, f/4 to 5.6

- lens: US5687401A/table-6
- source: US5687401A
- example: Table 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.145 to 121.275
- f_number: 4 to 5.6
- half_field_deg: 28.3 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 3 aspheric surfaces. The focal length is 39.145 to
121.275 mm at f/4 to 5.6, with a half field of 28.3 to 10 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.145 | 4 | 28.3 | 1.132 | 8.214 | 20.716 | 7 |
| 2 | 68.9 | 5 | 17 | 18.467 | 2.633 | 9.873 | 26.34 |
| 3 | 121.275 | 5.6 | 10 | 28.882 | 1.982 | 1.626 | 59.655 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.187 | 1.1 | 1.67087 / 31.05 | element 1 |
| 2 | 20.775 | 1.4 | air |  |
| 3 | 20.786 | 3.74 | 1.51379 / 67.34 | element 2 |
| 4 | 81.03 | d4 | air |  |
| 5 | 88.447 | 0.8 | 1.83699 / 32.86 | element 3 |
| 6 | 12.093 | 0.174 | air |  |
| 7 | 12.313 | 3.241 | 1.8284 / 24.19 | element 4 |
| 8 | 43.605 | d8 | air |  |
| 9 | infinity | 3.185 | air | stop |
| 10 | -59.963 | 2.278 | 1.80773 / 24.69 | element 5, asphere |
| 11 | 38.406 | 0.1 | air | asphere |
| 12 | 46.833 | 6.96 | 1.64422 / 57.8 | element 6 |
| 13 | -12.937 | d13 | air |  |
| 14 | -41.763 | 3.284 | 1.84666 / 23.78 | element 7 |
| 15 | -25.331 | 2.635 | air | asphere |
| 16 | -17.159 | 1.5 | 1.70868 / 52.85 | element 8 |
| 17 | 192.364 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 56.746 | -2.683E-04 | 1.343E-06 | -2.187E-08 | 1.125E-10 |
| 11 | -57.59 | -6.78E-05 | 6.62E-08 | 7.68E-09 | -4.916E-11 |
| 15 | 1.086 | -4.82E-06 | -7.351E-09 | 1.812E-10 | -3.18E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.145 | mm | 0.157 | printed | Table 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.23487 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 68.9 | mm | 0.276 | printed | Table 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.34 | mm | 0.4134 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 121.275 | mm | 0.485 | printed | Table 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.655 | mm | 0.72765 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 9 here, so later surfaces count one more.
- The table was read by an AI from the text of the patent and traced before it was taken.
