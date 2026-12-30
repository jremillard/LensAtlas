# Zoom lens, 8 elements, 39.135 to 111.52 mm, f/4 to 5.6

- lens: US5687401A/table-3
- source: US5687401A
- example: Table 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.135 to 111.52
- f_number: 4 to 5.6
- half_field_deg: 29.6 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.135 to
111.52 mm at f/4 to 5.6, with a half field of 29.6 to 10.8 degrees. The table gives 3 positions.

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
| 1 | 39.135 | 4 | 29.6 | 1.959 | 8.264 | 18.039 | 7 |
| 2 | 66.065 | 5 | 17.8 | 16.141 | 2.539 | 9.582 | 24.606 |
| 3 | 111.52 | 5.6 | 10.8 | 22.645 | 2.553 | 3.064 | 56.376 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.097 | 1.1 | 1.65572 / 30.63 | element 1 |
| 2 | 18.697 | 1.091 | air |  |
| 3 | 18.659 | 4.629 | 1.6112 / 59.59 | element 2 |
| 4 | 46.28 | d4 | air |  |
| 5 | 251.809 | 0.8 | 1.83889 / 30.55 | element 3 |
| 6 | 9.997 | 4.2 | 1.81182 / 24.59 | element 4 |
| 7 | 61 | d7 | air |  |
| 8 | infinity | 1.639 | air | stop |
| 9 | -63.799 | 2.253 | 1.80286 / 24.82 | element 5, asphere |
| 10 | 36.064 | 0.1 | air | asphere |
| 11 | 40.515 | 7.23 | 1.67944 / 56.17 | element 6 |
| 12 | -12.759 | d12 | air |  |
| 13 | -17.769 | 5 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -15.171 | 1.095 | air | asphere |
| 15 | -15.907 | 1.5 | 1.6968 / 55.46 | element 8 |
| 16 | -39920.342 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 64.536 | -2.828E-04 | 1.4E-06 | -3.32E-08 | 1.484E-10 |
| 10 | -48.299 | -5.833E-05 | 2.487E-07 | 2.687E-09 | 2.328E-12 |
| 13 | -1.406 | 1.283E-05 | 7.901E-08 | 7.864E-10 | -3.91E-12 |
| 14 | 0.104 | 3.132E-05 | 9.547E-08 | 4.456E-10 | 2.97E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.135 | mm | 0.157 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.23481 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 66.065 | mm | 0.264 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.606 | mm | 0.39639 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 111.52 | mm | 0.446 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.376 | mm | 0.66912 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 8 here, so later surfaces count one more.
- The table was read by an AI from the text of the patent and traced before it was taken.
