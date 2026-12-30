# Zoom lens, 7 elements, 7.95 to 22.72 mm, f/2.8 to 5.01

- lens: US6710934B2/embodiment-9
- source: US6710934B2
- example: Ninth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.95 to 22.72
- f_number: 2.8 to 5.01
- half_field_deg: 30.3 to 11.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 7.95 to 22.72 mm at f/2.8 to 5.01, with a half
field of 30.3 to 11.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.95 | 2.8 | 30.3 | 19.618 | 8.415 | 3.02 | 1.408658 |
| 2 | 15.15 | 3.93 | 16.5 | 7.869 | 17.781 | 1.827 | 1.407284 |
| 3 | 22.72 | 5.01 | 11.12 | 2.948 | 25.946 | 1.804 | 1.408935 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1.5 | 1.8043 / 45.9 | element 1 |
| 2 | 6.762 | 2.33 | air | asphere |
| 3 | 12.524 | 2.33 | 1.847 / 23.8 | element 2 |
| 4 | 46.974 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 10.12 | 3.5 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -18.162 | 0.36 | air |  |
| 8 | 13.992 | 2.34 | 1.835 / 43 | element 4 |
| 9 | -7.02 | 0.6 | 1.6727 / 32.2 | element 5 |
| 10 | 5.5 | d10 | air |  |
| 11 | 20.569 | 2.16 | 1.5168 / 64.2 | element 6 |
| 12 | -40.272 | d12 | air |  |
| 13 | infinity | 3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.795625 | 2.45386E-05 | 6.08104E-07 | -2.37189E-08 | 2.29752E-10 |
| 6 | -3.602351 | -3.13322E-05 | -4.86705E-06 | -3.04382E-07 | 7.53285E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.95 | mm | 0.0318 | printed | Ninth embodiment in text.md |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | Ninth embodiment in text.md |
| f_3 | focal length | position 3 | 22.72 | mm | 0.0909 | printed | Ninth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
