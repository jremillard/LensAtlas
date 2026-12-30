# Zoom lens, 6 elements, 36.22 to 67.55 mm, f/4.7 to 7.3

- lens: US5216547A/embodiment-4
- source: US5216547A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 67.55
- f_number: 4.7 to 7.3
- half_field_deg: 30.8 to 17.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit variable focal length
lens system". It has 6 elements and 2 aspheric surfaces. The focal length is 36.22 to 67.55 mm at
f/4.7 to 7.3, with a half field of 30.8 to 17.75 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d13 | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.7 | 4 | 13.926 | 8.89 | 30.8 |
| 2 | 49.46 | 5.8 | 7.509 | 8.705 | 19.48 | 23.6 |
| 3 | 67.55 | 7.3 | 10.09 | 4.476 | 33.94 | 17.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.753 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 10.026 | 0.5 | air |  |
| 3 | 9.97 | 3.95 | 1.48749 / 70.2 | element 2 |
| 4 | 30.359 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -9.144 | 1 | 1.7725 / 49.66 | element 3 |
| 7 | -14.257 | 0.2 | air |  |
| 8 | -16.664 | 2.3 | 1.6223 / 53.2 | element 4 |
| 9 | -12.001 | 0.2 | air | asphere |
| 10 | -496.546 | 2.25 | 1.51633 / 64.15 | element 5 |
| 11 | -15.11 | d11 | air |  |
| 12 | -16.508 | 2 | 1.6516 / 58.52 | element 6, asphere |
| 13 | -464.654 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 6.7467E-05 | -6.8792E-07 | 4.2566E-08 |
| 12 | 0 | 4.5117E-05 | -1.509E-08 | 5.0234E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.89 | mm | 0.21732 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 49.46 | mm | 0.198 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.48 | mm | 0.29676 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 33.94 | mm | 0.4053 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The angles of view are unreadable in text.md, only "35.5" is left. They are taken from the other
  examples, which have the same three focal lengths: 61.6, 47.2 and 35.5 degrees, full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
