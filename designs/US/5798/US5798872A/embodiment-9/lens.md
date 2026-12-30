# Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.27

- lens: US5798872A/embodiment-9
- source: US5798872A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.27
- half_field_deg: 34.9 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
1 aspheric surface. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.27, with a half field of 34.9
to 12.2 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d11 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 34.9 | 1.29761 | 10.58862 | 9.84483 | 0.99433 | 0.0001382234 |
| 2 | 8.31 | 3.16 | 20.6 | 7.1031 | 4.78313 | 6.54027 | 4.29889 | 0.0001397176 |
| 3 | 14.4 | 4.27 | 12.2 | 9.88411 | 2.00212 | 1.5 | 9.33916 | 3.76195e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.9414 | 3 | 1.51633 / 64.15 | element 1 |
| 2 | -405.6934 | d2 | air |  |
| 3 | 15.1541 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 4.9491 | 5.4245 | air |  |
| 5 | -27.8407 | 1.1026 | 1.72916 / 54.68 | element 3 |
| 6 | 15.5236 | 0.3119 | air |  |
| 7 | 9.1363 | 1.8 | 1.84666 / 23.78 | element 4 |
| 8 | 14.9186 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | -23.6198 | 1.3 | 1.60311 / 60.68 | element 5 |
| 11 | -11.1802 | d11 | air |  |
| 12 | 6.9398 | 3.46 | 1.6779 / 55.33 | element 6, asphere |
| 13 | 60.1072 | 0.1285 | air |  |
| 14 | 19.8796 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 6.3091 | 0.8753 | air |  |
| 16 | 22.7725 | 2.2 | 1.6968 / 55.53 | element 8 |
| 17 | -18.9361 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.15 | element 9 |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 2.1 | 1.51633 / 64.15 | element 10 |
| 21 | infinity | 4.22 | 1.617 / 62.8 | element 11 |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.15 | element 12 |
| 24 | infinity | 1.2 | air |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.2891E-04 | -2.1934E-06 | -7.445E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text also prints spaces for near object distances; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
