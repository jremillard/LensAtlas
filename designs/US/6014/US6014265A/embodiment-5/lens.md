# Zoom lens, 7 elements, 30.5 to 117 mm, f/3.27 to 12.52

- lens: US6014265A/embodiment-5
- source: US6014265A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 117
- f_number: 3.27 to 12.52
- half_field_deg: 30.8 to 8.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 30.5 to 117 mm at f/3.27 to 12.52, with a half field of
30.8 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 3.27 | 30.8 | 1 | 5.617 | 13.984 | 6.996 |
| 2 | 60 | 6.43 | 16.6 | 10.563 | 14.145 | 5.52 | 25.834 |
| 3 | 117 | 12.52 | 8.4 | 19.517 | 18.217 | 0.2 | 62.591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.684 | 2 | 1.80518 / 25.42 | element 1 |
| 2 | -48.592 | 0.1 | air |  |
| 3 | 115.032 | 3.313 | 1.51633 / 64.14 | element 2 |
| 4 | -24.247 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 181.092 | 5 | 1.84666 / 23.78 | element 3 |
| 7 | -50.066 | d7 | air |  |
| 8 | -17.228 | 5 | 1.51633 / 64.14 | element 4, asphere |
| 9 | -12.792 | 0.2 | air |  |
| 10 | -44.027 | 3.28 | 1.80518 / 25.42 | element 5 |
| 11 | 56.132 | 4.782 | 1.56883 / 56.36 | element 6 |
| 12 | -15.554 | d12 | air |  |
| 13 | -20.097 | 1.5 | 1.72916 / 54.68 | element 7, asphere |
| 14 | 51.095 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.32946 | -1.55754E-04 | -1.24055E-06 | 2.57622E-08 | -4.82018E-10 |
| 13 | -0.28327 | 4.349E-05 | -3.75099E-08 | 3.3148E-10 | -3.16708E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.996 | mm | 0.183 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.834 | mm | 0.36 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.468 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.591 | mm | 0.702 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 1 has lost its minus sign (17.684 in print). The focal
  length and the distance of the image then follow at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
