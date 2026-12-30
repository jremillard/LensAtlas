# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.9 to 3.6

- lens: US6982836B2/embodiment-1
- source: US6982836B2
- example: Embodiment 1, table 1A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.94 to 56.6
- f_number: 2.9 to 3.6
- half_field_deg: 31.2 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 5.94 to 56.6 mm at f/2.9 to 3.6, with a half field of 31.2 to
3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 12, at the distance s12 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | s12 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.94 | 2.9 | 31.2 | 0.83 | 22.1 | 21.4 | 13.68 | 0.8 | 5.67 |
| 2 | 18 | 3.2 | 10.6 | 12.82 | 10.1 | 9.4 | 9.87 | 4.61 | 5.67 |
| 3 | 56.6 | 3.6 | 3.4 | 21.03 | 1.9 | 1.2 | 12.78 | 1.7 | 5.67 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.829 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 27.662 | 5.57 | 1.497 / 81.6 | element 2 |
| 3 | -174.104 | 0.1 | air |  |
| 4 | 25.347 | 3.72 | 1.72916 / 54.7 | element 3 |
| 5 | 79.191 | d5 | air |  |
| 6 | 34.822 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.429 | 2.81 | air |  |
| 8 | -12.854 | 3.39 | 1.84666 / 23.8 | element 5 |
| 9 | -5.73 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 45.452 | 0.34 | air |  |
| 11 | 23.938 | 1.87 | 1.64769 / 33.8 | element 7 |
| 12 | -41.572 | d12 | air |  |
| 13 | 13.5 | 2.31 | 1.497 / 81.6 | element 8, asphere |
| 14 | -14.03 | 0.9 | 1.61293 / 37 | element 9 |
| 15 | -106.309 | d15 | air |  |
| 16 | 15.792 | 2.22 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -38.529 | 5.88 | air |  |
| 18 | 15.674 | 0.9 | 1.84666 / 23.8 | element 11 |
| 19 | 6.512 | 2.32 | 1.51742 / 52.4 | element 12 |
| 20 | 27.209 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1 | -1.0975E-05 | 7.4001E-07 | 0 |
| 16 | -1 | -5.8875E-05 | 1.1028E-07 | -5.7869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 1, table 1A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.67 | mm | 0.03 | printed | Embodiment 1, table 1A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 1, table 1A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 5.67 | mm | 0.03 | printed | Embodiment 1, table 1A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 1, table 1A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 5.67 | mm | 0.03 | printed | Embodiment 1, table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
