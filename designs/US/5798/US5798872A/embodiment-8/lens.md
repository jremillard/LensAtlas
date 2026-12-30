# Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.61

- lens: US5798872A/embodiment-8
- source: US5798872A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.61
- half_field_deg: 35 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
1 aspheric surface. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.61, with a half field of 35 to
12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35 | 1.43242 | 10.61016 | 8.71208 | 0.90211 | -0.006954678 |
| 2 | 8.31 | 3.23 | 20.6 | 7.53979 | 4.5028 | 6.01416 | 3.60003 | -0.007331132 |
| 3 | 14.4 | 4.61 | 12.2 | 10.04047 | 2.00212 | 1.41509 | 8.1991 | -0.009885067 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.2992 | 3 | 1.51633 / 64.15 | element 1 |
| 2 | -157.825 | d2 | air |  |
| 3 | 41.8214 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 6.9783 | 4.9592 | air |  |
| 5 | -19.684 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 11.1778 | 1.8 | 1.84666 / 23.78 | element 4 |
| 7 | 24.5817 | d7 | air |  |
| 8 | 17.7652 | 1.3 | 1.51633 / 64.15 | element 5 |
| 9 | 35.2411 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 7.1767 | 3.5312 | 1.6779 / 55.33 | element 6, asphere |
| 12 | -96.4251 | 0 | air |  |
| 13 | 22.1881 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 6.6315 | 0.9544 | air |  |
| 15 | 28.0121 | 2.2 | 1.6968 / 55.53 | element 8 |
| 16 | -14.4998 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.15 | element 9 |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 2.1 | 1.51633 / 64.15 | element 10 |
| 20 | infinity | 4.22 | 1.617 / 62.8 | element 11 |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.15 | element 12 |
| 23 | infinity | 1.1982 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.6075E-04 | -1.0505E-06 | -6.7194E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text also prints spaces for near object distances; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
