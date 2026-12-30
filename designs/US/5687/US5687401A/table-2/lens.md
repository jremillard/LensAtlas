# Zoom lens, 8 elements, 39.145 to 111.572 mm, f/4 to 5.6

- lens: US5687401A/table-2
- source: US5687401A
- example: Table 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.145 to 111.572
- f_number: 4 to 5.6
- half_field_deg: 28.3 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.145 to
111.572 mm at f/4 to 5.6, with a half field of 28.3 to 10.9 degrees. The table gives 3 positions.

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
| 1 | 39.145 | 4 | 28.3 | 1.575 | 1.661 | 18.35 | 7 |
| 2 | 66.084 | 5 | 17.7 | 11.652 | 1.218 | 8.717 | 26.136 |
| 3 | 111.572 | 5.6 | 10.9 | 17.377 | 2.462 | 1.747 | 57.526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.947 | 1.1 | 1.83769 / 23.98 | element 1 |
| 2 | 17.194 | 0.1 | air |  |
| 3 | 16.907 | 3.183 | 1.67383 / 56.41 | element 2 |
| 4 | 44.167 | d4 | air |  |
| 5 | 234.183 | 0.8 | 1.83918 / 30.23 | element 3 |
| 6 | 8.684 | 3.674 | 1.84666 / 23.78 | element 4 |
| 7 | 58.173 | d7 | air |  |
| 8 | infinity | 3.377 | air | stop |
| 9 | -48.324 | 2.678 | 1.79644 / 24.99 | element 5, asphere |
| 10 | 32.837 | 0.1 | air | asphere |
| 11 | 39.986 | 5.581 | 1.65439 / 57.3 | element 6 |
| 12 | -12.238 | d12 | air |  |
| 13 | -27.973 | 3.53 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -19.303 | 1.365 | air | asphere |
| 15 | -15.546 | 1.5 | 1.6968 / 55.46 | element 8 |
| 16 | 267.515 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 35.484 | -2.994E-04 | 1.634E-06 | -2.508E-08 | -7.12E-11 |
| 10 | -43.497 | -5.346E-05 | 2.013E-07 | 6.173E-09 | -7.633E-11 |
| 13 | -0.089 | 1.807E-06 | -1.004E-08 | 1.698E-09 | -9.591E-12 |
| 14 | 0.865 | 1.629E-06 | -1.946E-08 | 1.739E-09 | -5.075E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.145 | mm | 0.157 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.23487 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 66.084 | mm | 0.264 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.136 | mm | 0.396504 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 111.572 | mm | 0.446 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.526 | mm | 0.669432 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 8 here, so later surfaces count one more.
- The table was read by an AI from the text of the patent and traced before it was taken.
