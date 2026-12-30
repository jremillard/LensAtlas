# Zoom lens, 5 elements, 28.54 to 54.96 mm, f/4.65 to 8.95

- lens: US6333824B1/embodiment-3
- source: US6333824B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.54 to 54.96
- f_number: 4.65 to 8.95
- half_field_deg: 30.7 to 17.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 5 elements and 4 aspheric surfaces. The focal length is 28.54 to 54.96 mm at f/4.65
to 8.95, with a half field of 30.7 to 17.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28.54 | 4.65 | 30.7 | 7.98702 | 7.98199 |
| 2 | 40 | 6.52 | 23.3 | 4.4769 | 19.07382 |
| 3 | 54.96 | 8.95 | 17.48 | 2.09682 | 33.55542 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -188.7997 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 62.9436 | 0.4308 | air |  |
| 3 | 18.2226 | 1.5 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 17.5599 | 3.4811 | air | asphere |
| 5 | 56.4289 | 2.8 | 1.51633 / 64.14 | element 3 |
| 6 | -9.0351 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -21.0489 | 1.7777 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -17.8258 | 4.8812 | air | asphere |
| 10 | -7.5554 | 1.2 | 1.741 / 52.64 | element 5 |
| 11 | -20.2518 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.8977E-04 | -5.9615E-06 | -8.2693E-08 | 7.1913E-11 |
| 4 | 0 | 8.7209E-05 | -3.9321E-06 | 9.9717E-08 | -4.0327E-11 |
| 8 | 0 | 1.9347E-04 | 3.2239E-06 | -1.063E-07 | 1.5554E-10 |
| 9 | 0 | 8.6932E-06 | 2.7178E-06 | -1.1459E-07 | -5.3802E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.54 | mm | 0.114 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.98199 | mm | 0.17124 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.07382 | mm | 0.24 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54.96 | mm | 0.22 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.55542 | mm | 0.32976 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 44.0. The table gives 40.0, and the printed back focus and
  half field of that position agree with it (the picture height stays 17.25 mm). 40.0 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
