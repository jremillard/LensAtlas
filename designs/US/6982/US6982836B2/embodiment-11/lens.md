# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.9 to 3.6

- lens: US6982836B2/embodiment-11
- source: US6982836B2
- example: Embodiment 11, table 11A in text.md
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
| 1 | 5.94 | 2.9 | 31.2 | 1.1 | 22.65 | 21.4 | 13.81 | 0.8 | 4.19 |
| 2 | 18 | 3.2 | 10.6 | 12.83 | 10.91 | 9.66 | 9.93 | 4.69 | 4.19 |
| 3 | 56.6 | 3.6 | 3.4 | 20.95 | 2.79 | 1.54 | 12.96 | 1.65 | 4.19 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.185 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 28.947 | 6.09 | 1.43875 / 95 | element 2 |
| 3 | -91.99 | 0.1 | air |  |
| 4 | 24.938 | 3.98 | 1.7725 / 49.6 | element 3 |
| 5 | 82.093 | d5 | air |  |
| 6 | 82.176 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.086 | 2.51 | air |  |
| 8 | -15.428 | 3.16 | 1.84666 / 23.8 | element 5 |
| 9 | -6.761 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 23.456 | 0.41 | air |  |
| 11 | 18.509 | 1.96 | 1.72825 / 28.5 | element 7 |
| 12 | -53.039 | d12 | air |  |
| 13 | 11.255 | 2.62 | 1.43312 / 95.2 | element 8, asphere |
| 14 | -18.768 | 0.9 | 1.62588 / 35.7 | element 9 |
| 15 | -106.749 | d15 | air |  |
| 16 | 14.13 | 3 | 1.58636 / 60.9 | element 10, asphere |
| 17 | -37.189 | 6.14 | air |  |
| 18 | 25.209 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 6.692 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 54.789 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | -1 | 6.6091E-06 | 0 |
| 16 | -1 | -7.3349E-05 | -9.2249E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 11, table 11A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.19 | mm | 0.03 | printed | Embodiment 11, table 11A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 11, table 11A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.19 | mm | 0.03 | printed | Embodiment 11, table 11A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 11, table 11A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.19 | mm | 0.03 | printed | Embodiment 11, table 11A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
