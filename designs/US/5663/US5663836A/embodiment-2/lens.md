# Zoom lens, 4 elements, 35 to 70 mm, f/5.42 to 8

- lens: US5663836A/embodiment-2
- source: US5663836A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 5.42 to 8
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 4 elements and 4 aspheric surfaces. The focal length is 35 to 70 mm at f/5.42 to
8, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 35 | 5.42 | 31.68 | 24.654 | 44.4 |
| 2 | 49.5 | 6.49 | 23.575 | 12.199 | 54.9 |
| 3 | 70 | 8 | 17.15 | 3.395 | 69.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.667 | 1.77 | 1.695 / 42.16 | element 1, asphere |
| 2 | 16.978 | 6.7 | air | asphere |
| 3 | 22.048 | 3 | 1.80518 / 25.43 | element 2 |
| 4 | 31.985 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.995 | 10.3 | 1.497 / 81.61 | element 3, asphere |
| 7 | -551.568 | 2.34 | air |  |
| 8 | -55.111 | 2 | 1.76182 / 26.52 | element 4, asphere |
| 9 | 141.75 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0049 | 4.3429E-06 | -1.3506E-10 | -2.9536E-11 | 0 |
| 2 | 0.1585 | -5.6237E-06 | 3.828E-08 | -5.1975E-10 | 0 |
| 6 | -0.0535 | 2.384E-06 | 5.619E-08 | 1.583E-09 | 7.1618E-12 |
| 8 | 0.6434 | -1.2066E-04 | -2.6085E-07 | -3.9344E-08 | 4.3534E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 44.4 | mm | 0.06 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.9 | mm | 0.06 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.7 | mm | 0.06 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0026 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
