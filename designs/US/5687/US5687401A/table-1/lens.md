# Zoom lens, 8 elements, 39.141 to 111.544 mm, f/4 to 5.6

- lens: US5687401A/table-1
- source: US5687401A
- example: Table 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.141 to 111.544
- f_number: 4 to 5.6
- half_field_deg: 28.4 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.141 to
111.544 mm at f/4 to 5.6, with a half field of 28.4 to 10.8 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39.141 | 4 | 28.4 | 1.496 | 7.367 | 19.365 | 7 |
| 2 | 66.077 | 5 | 17.7 | 16.681 | 2.351 | 9.195 | 25.668 |
| 3 | 111.544 | 5.6 | 10.8 | 25.231 | 1.407 | 1.59 | 57.369 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.147 | 1 | 1.6727 / 32.17 | element 1 |
| 2 | 19.742 | 0.477 | air |  |
| 3 | 19.636 | 3.425 | 1.6968 / 55.46 | element 2 |
| 4 | 54.266 | d4 | air |  |
| 5 | 106.585 | 0.8 | 1.84002 / 29.32 | element 3 |
| 6 | 9.691 | 3.933 | 1.83271 / 24.09 | element 4 |
| 7 | 50.012 | d7 | air |  |
| 8 | infinity | 3.1 | air | stop |
| 9 | -60.903 | 2.364 | 1.80518 / 25.46 | element 5, asphere |
| 10 | 35.676 | 0.1 | air | asphere |
| 11 | 42.546 | 7 | 1.62299 / 58.12 | element 6 |
| 12 | -12.395 | d12 | air |  |
| 13 | -42.412 | 3.529 | 1.80518 / 25.46 | element 7, asphere |
| 14 | -24.2 | 2.48 | air | asphere |
| 15 | -16.641 | 1.5 | 1.6968 / 55.46 | element 8 |
| 16 | 160.352 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 60.425 | -2.833E-04 | 1.641E-06 | -3.526E-08 | 1.648E-10 |
| 10 | -52.774 | -5.498E-05 | 3.943E-08 | 4.39E-09 | -1.532E-11 |
| 13 | 0.901 | -1.901E-06 | 5.466E-08 | 3.297E-10 | -4.127E-12 |
| 14 | 1.302 | -4.423E-06 | -1.032E-08 | 1.083E-09 | -5.274E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.141 | mm | 0.157 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.234846 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 66.077 | mm | 0.264 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.668 | mm | 0.396462 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 111.544 | mm | 0.446 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.369 | mm | 0.669264 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 8 here, so later surfaces count one more.
- The table was read by an AI from the text of the patent and traced before it was taken.
