# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6

- lens: US6982836B2/embodiment-5
- source: US6982836B2
- example: Embodiment 5, table 5A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.94 to 56.6
- f_number: 2.8 to 3.6
- half_field_deg: 31.4 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 5.94 to 56.6 mm at f/2.8 to 3.6, with a half field of 31.4 to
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
| 1 | 5.94 | 2.8 | 31.4 | 0.92 | 22.1 | 21.4 | 13.29 | 0.8 | 6.41 |
| 2 | 18 | 3.2 | 10.6 | 12.92 | 10.1 | 9.4 | 9.54 | 4.55 | 6.41 |
| 3 | 56.6 | 3.6 | 3.4 | 21.12 | 1.9 | 1.2 | 12.58 | 1.52 | 6.41 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.832 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 27.636 | 5.55 | 1.497 / 81.6 | element 2 |
| 3 | -178.876 | 0.1 | air |  |
| 4 | 25.457 | 3.68 | 1.72916 / 54.7 | element 3 |
| 5 | 78.187 | d5 | air |  |
| 6 | 42.092 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.464 | 2.73 | air |  |
| 8 | -12.922 | 3.29 | 1.84666 / 23.8 | element 5 |
| 9 | -5.841 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 42.578 | 0.35 | air |  |
| 11 | 23.354 | 1.93 | 1.64769 / 33.8 | element 7 |
| 12 | -35.698 | d12 | air |  |
| 13 | 12.974 | 2.34 | 1.43426 / 95 | element 8, asphere |
| 14 | -13.742 | 0.9 | 1.61293 / 37 | element 9 |
| 15 | -46.19 | d15 | air |  |
| 16 | 16.705 | 2.25 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -37.252 | 5.54 | air |  |
| 18 | 14.26 | 0.9 | 1.84666 / 23.8 | element 11 |
| 19 | 6.495 | 2.31 | 1.51742 / 52.4 | element 12 |
| 20 | 22.563 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1 | -1.3404E-05 | 1.2644E-06 | -2.8995E-08 |
| 16 | -1 | -5.6029E-05 | 1.0702E-07 | -5.1595E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 5, table 5A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.41 | mm | 0.03 | printed | Embodiment 5, table 5A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 5, table 5A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6.41 | mm | 0.03 | printed | Embodiment 5, table 5A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 5, table 5A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 6.41 | mm | 0.03 | printed | Embodiment 5, table 5A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
