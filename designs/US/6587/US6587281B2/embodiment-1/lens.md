# Zoom lens, 12 elements, 5.864 to 58.871 mm, f/2.8 to 3.68

- lens: US6587281B2/embodiment-1
- source: US6587281B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.864 to 58.871
- f_number: 2.8 to 3.68
- half_field_deg: 30.46 to 3.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
12 elements and 2 aspheric surfaces. The focal length is 5.864 to 58.871 mm at f/2.8 to 3.68, with a
half field of 30.46 to 3.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.864 | 2.8 | 30.46 | 0.8 | 20.94 | 4.74 | 3.75 | 6.6 | 1 |
| 2 | 15.901 | 3.26 | not given | 10.91 | 10.77 | 1.29 | 5.42 | 8.43 | 1 |
| 3 | 58.871 | 3.68 | 3.18 | 19.99 | 2.2 | 0.8 | 11.17 | 2.86 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.315 | 1.42 | 1.84666 / 23.78 | element 1 |
| 2 | 27.477 | 6.07 | 1.6779 / 55.34 | element 2 |
| 3 | -4021.223 | 0.1 | air |  |
| 4 | 24.395 | 3.71 | 1.72916 / 54.68 | element 3 |
| 5 | 67.21 | d5 | air |  |
| 6 | 60.579 | 0.95 | 1.8061 / 40.92 | element 4 |
| 7 | 7.551 | 4.92 | air |  |
| 8 | -27.873 | 0.85 | 1.51633 / 64.14 | element 5 |
| 9 | 9.394 | 2.97 | 1.84666 / 23.78 | element 6 |
| 10 | 30.69 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.716 | 3.24 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -220.124 | 0.1 | air |  |
| 14 | 6.966 | 2 | 1.72342 / 37.95 | element 8 |
| 15 | 24.874 | 0.85 | 1.84666 / 23.78 | element 9 |
| 16 | 5.372 | d16 | air |  |
| 17 | -28.096 | 1 | 1.80518 / 25.42 | element 10 |
| 18 | 105.63 | 0.1 | air |  |
| 19 | 9.7 | 3.11 | 1.58913 / 61.25 | element 11, asphere |
| 20 | -13.116 | d20 | air |  |
| 21 | infinity | 3.5 | 1.51633 / 64.14 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 1.416 | -1.02903E-04 | -4.90876E-07 | -3.41834E-08 |
| 19 | 0.489 | -4.55746E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.864 | mm | 0.0235 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.03 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.901 | mm | 0.0636 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.03 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 58.871 | mm | 0.235 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.03 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends at the image, 1 mm behind the last plate; the calculated image lies there at all
  three positions.
- The text prints "A_4 = -4.55746 x 10^4" for surface 19. The minus sign of the power is lost: with
  10^-4 real rays are sharp at full aperture at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
