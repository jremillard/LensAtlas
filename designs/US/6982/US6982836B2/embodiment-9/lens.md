# Zoom lens, 12 elements, 5.91 to 56.6 mm, f/2.9 to 3.4

- lens: US6982836B2/embodiment-9
- source: US6982836B2
- example: Embodiment 9, table 9A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 56.6
- f_number: 2.9 to 3.4
- half_field_deg: 31.3 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 3
aspheric surfaces. The focal length is 5.91 to 56.6 mm at f/2.9 to 3.4, with a half field of 31.3 to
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
| 1 | 5.91 | 2.9 | 31.3 | 1.12 | 22.56 | 21.31 | 12.1 | 0.8 | 6.28 |
| 2 | 18 | 3.4 | 10.6 | 12.75 | 10.93 | 9.68 | 8.26 | 4.63 | 6.28 |
| 3 | 56.6 | 3.4 | 3.4 | 20.92 | 2.76 | 1.51 | 11.38 | 1.52 | 6.28 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.132 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 28.852 | 6.03 | 1.48749 / 70.2 | element 2 |
| 3 | -100 | 0.1 | air |  |
| 4 | 25.25 | 4.09 | 1.7725 / 49.6 | element 3 |
| 5 | 91.368 | d5 | air |  |
| 6 | 104.871 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.619 | 2.46 | air |  |
| 8 | -19.286 | 3.27 | 1.84666 / 23.8 | element 5 |
| 9 | -6.776 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 17.947 | 0.39 | air |  |
| 11 | 15.516 | 1.96 | 1.72825 / 28.5 | element 7 |
| 12 | -104.266 | d12 | air |  |
| 13 | 11.248 | 2.62 | 1.43312 / 95.2 | element 8, asphere |
| 14 | -18.768 | 0.9 | 1.62588 / 35.7 | element 9 |
| 15 | -106.721 | d15 | air |  |
| 16 | 11.746 | 3 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -58.024 | 3.77 | air | asphere |
| 18 | 28.438 | 1 | 1.71736 / 29.5 | element 11 |
| 19 | 5.672 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 33.625 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | -1 | 3.379E-06 | 0 |
| 16 | -1 | 6.6354E-05 | 2.9304E-06 |
| 17 | -1 | 1.5598E-04 | 2.8865E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | Embodiment 9, table 9A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.28 | mm | 0.03 | printed | Embodiment 9, table 9A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 9, table 9A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6.28 | mm | 0.03 | printed | Embodiment 9, table 9A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 9, table 9A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 6.28 | mm | 0.03 | printed | Embodiment 9, table 9A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
