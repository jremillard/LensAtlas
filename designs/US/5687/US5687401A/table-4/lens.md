# Zoom lens, 8 elements, 39.14 to 111.559 mm, f/4 to 5.7

- lens: US5687401A/table-4
- source: US5687401A
- example: Table 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 111.559
- f_number: 4 to 5.7
- half_field_deg: 28.4 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 2 aspheric surfaces. The focal length is 39.14 to
111.559 mm at f/4 to 5.7, with a half field of 28.4 to 10.8 degrees. The table gives 3 positions.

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
| 1 | 39.14 | 4 | 28.4 | 0.874 | 4.217 | 20.113 | 7 |
| 2 | 66.078 | 5 | 17.7 | 13.039 | 2.752 | 9.412 | 29.331 |
| 3 | 111.559 | 5.7 | 10.8 | 20.485 | 2.905 | 1.812 | 65.717 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.795 | 1.1 | 1.66106 / 30.32 | element 1 |
| 2 | 20.301 | 1.5 | air |  |
| 3 | 19.175 | 2.908 | 1.56883 / 62.41 | element 2 |
| 4 | 55.532 | d4 | air |  |
| 5 | 40.205 | 0.8 | 1.83999 / 29.36 | element 3 |
| 6 | 8.718 | 3.705 | 1.81512 / 24.51 | element 4 |
| 7 | 36.141 | d7 | air |  |
| 8 | infinity | 2.111 | air | stop |
| 9 | -24.986 | 3.433 | 1.79617 / 25 | element 5, asphere |
| 10 | 62.699 | 0.1 | air |  |
| 11 | 43.62 | 6.88 | 1.69453 / 55.55 | element 6 |
| 12 | -13.541 | d12 | air |  |
| 13 | -29.448 | 3.417 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -20.203 | 1.124 | air |  |
| 15 | -18.035 | 1.5 | 1.6968 / 55.46 | element 8 |
| 16 | 175.409 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -5.208 | -1.485E-04 | -7.886E-07 | 3.378E-09 | -2.042E-10 |
| 13 | -1.165 | 3.401E-06 | 2.266E-08 | -2.116E-10 | 4.777E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | Table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.23484 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 66.078 | mm | 0.264 | printed | Table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.331 | mm | 0.396468 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 111.559 | mm | 0.446 | printed | Table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.717 | mm | 0.669354 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 8 here, so later surfaces count one more.
- The table was read by an AI from the text of the patent and traced before it was taken.
