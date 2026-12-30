# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.9 to 3.6

- lens: US6982836B2/embodiment-10
- source: US6982836B2
- example: Embodiment 10, table 10A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.94 to 56.6
- f_number: 2.9 to 3.6
- half_field_deg: 31.3 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 5.94 to 56.6 mm at f/2.9 to 3.6, with a half field of 31.3 to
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
| 1 | 5.94 | 2.9 | 31.3 | 1.15 | 22.65 | 21.4 | 13.55 | 0.8 | 4.37 |
| 2 | 18 | 3.2 | 10.6 | 12.86 | 10.94 | 9.69 | 9.77 | 4.58 | 4.37 |
| 3 | 56.6 | 3.6 | 3.4 | 21.01 | 2.79 | 1.54 | 12.97 | 1.39 | 4.37 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.509 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 29.618 | 5.88 | 1.497 / 81.6 | element 2 |
| 3 | -106.238 | 0.1 | air |  |
| 4 | 25.365 | 3.88 | 1.7725 / 49.6 | element 3 |
| 5 | 80.491 | d5 | air |  |
| 6 | 108.017 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.222 | 2.46 | air |  |
| 8 | -17.114 | 3.27 | 1.84666 / 23.8 | element 5 |
| 9 | -6.917 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 23.494 | 0.39 | air |  |
| 11 | 18.155 | 1.96 | 1.72825 / 28.5 | element 7 |
| 12 | -69.555 | d12 | air |  |
| 13 | 11.255 | 2.62 | 1.43312 / 95.2 | element 8, asphere |
| 14 | -18.768 | 0.9 | 1.62588 / 35.7 | element 9 |
| 15 | -106.721 | d15 | air |  |
| 16 | 14.13 | 3 | 1.58636 / 60.9 | element 10, asphere |
| 17 | -37.189 | 5.83 | air |  |
| 18 | 20.676 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 6.477 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 32.702 | d20 | air |  |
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
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 10, table 10A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.37 | mm | 0.03 | printed | Embodiment 10, table 10A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 10, table 10A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.37 | mm | 0.03 | printed | Embodiment 10, table 10A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 10, table 10A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.37 | mm | 0.03 | printed | Embodiment 10, table 10A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
