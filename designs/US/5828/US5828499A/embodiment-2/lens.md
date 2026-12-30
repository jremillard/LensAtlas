# Zoom lens, 13 elements, 36 to 171.2499 mm, f/3.44 to 10

- lens: US5828499A/embodiment-2
- source: US5828499A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 171.2499
- f_number: 3.44 to 10
- half_field_deg: 31.3 to 7.005
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 36 to 171.2499 mm at f/3.44 to 10, with a half field of 31.3
to 7.005 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.44 | 31.3 | 2.125 | 5 | 2.9718 | 18.4888 | 7.5001 |
| 2 | 75 | 5.92 | 15.545 | 12.9749 | 3.1084 | 4.8634 | 9.2304 | 31.9616 |
| 3 | 171.2499 | 10 | 7.005 | 28.2736 | 1.25 | 6.7218 | 1.8688 | 76.4668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.1063 | 4 | 1.48749 / 70.41 | element 1 |
| 2 | -38.6959 | 1.375 | 1.86074 / 23.01 | element 2 |
| 3 | -59.7967 | d3 | air |  |
| 4 | -32.2454 | 1.125 | 1.8155 / 44.54 | element 3 |
| 5 | 23.2628 | 1.25 | air |  |
| 6 | 20.9504 | 3.125 | 1.80458 / 25.5 | element 4 |
| 7 | -58.3991 | 0.625 | air |  |
| 8 | -24.9827 | 1.125 | 1.8155 / 44.54 | element 5 |
| 9 | -8147.885 | d9 | air |  |
| 10 | -3267.0957 | 2.125 | 1.5168 / 64.1 | element 6 |
| 11 | -22.05 | d11 | air |  |
| 12 | infinity | 2.25 | air | stop |
| 13 | -42.035 | 1.25 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -62.4264 | 0.375 | air |  |
| 15 | 29.5534 | 3.375 | 1.48749 / 70.41 | element 8 |
| 16 | -13.8554 | 1.25 | 1.86074 / 23.01 | element 9 |
| 17 | -22.4913 | 1.75 | air |  |
| 18 | -25 | 1.625 | 1.49108 / 57.57 | element 10 |
| 19 | -20.8237 | d19 | air |  |
| 20 | -133.6625 | 3.125 | 1.80458 / 25.5 | element 11 |
| 21 | -24.155 | 0.125 | air |  |
| 22 | -44.7686 | 1.25 | 1.8042 / 46.51 | element 12 |
| 23 | -256.6016 | 4.625 | air |  |
| 24 | -15.5385 | 1.5 | 1.8155 / 44.54 | element 13 |
| 25 | 1974.3152 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.8947E-05 | -5.2465E-08 | 9.2663E-10 | -2.3836E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.5001 | mm | 0.216 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 31.9616 | mm | 0.45 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 171.2499 | mm | 0.685 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 76.4668 | mm | 1.0274994 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
