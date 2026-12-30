# Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6

- lens: US6982836B2/embodiment-4
- source: US6982836B2
- example: Embodiment 4, table 4A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 56
- f_number: 2.8 to 3.6
- half_field_deg: 31.2 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 3
aspheric surfaces. The focal length is 5.9 to 56 mm at f/2.8 to 3.6, with a half field of 31.2 to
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
| 1 | 5.9 | 2.8 | 31.2 | 0.8 | 21.95 | 21.25 | 13.35 | 0.8 | 4.78 |
| 2 | 18 | 3.2 | 10.6 | 12.76 | 9.99 | 9.29 | 9.6 | 4.55 | 4.78 |
| 3 | 56 | 3.6 | 3.4 | 20.85 | 1.9 | 1.2 | 12.58 | 1.57 | 4.78 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.995 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 27.499 | 5.63 | 1.497 / 81.6 | element 2 |
| 3 | -161.69 | 0.1 | air |  |
| 4 | 24.837 | 3.78 | 1.734 / 51.5 | element 3 |
| 5 | 77.075 | d5 | air |  |
| 6 | 31.831 | 1 | 1.8502 / 40.8 | element 4, asphere |
| 7 | 6.775 | 2.89 | air |  |
| 8 | -11.859 | 2.2 | 1.80518 / 25.4 | element 5 |
| 9 | -6.102 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 20.915 | 0.1 | air |  |
| 11 | 16.679 | 2.21 | 1.76182 / 26.5 | element 7 |
| 12 | -25.563 | d12 | air |  |
| 13 | 12.749 | 2.45 | 1.43426 / 95 | element 8, asphere |
| 14 | -10.865 | 1 | 1.61293 / 37 | element 9 |
| 15 | -36.389 | d15 | air |  |
| 16 | 16.36 | 2.82 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -37.266 | 6.13 | air |  |
| 18 | 16.567 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 6.888 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 30.611 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | -2.1522E-05 | 2.737E-06 | -1.0386E-07 | 1.2934E-09 |
| 13 | -1 | 1.6698E-05 | 1.8372E-06 | -7.8848E-08 | 0 |
| 16 | -1 | -6.7316E-05 | 2.2243E-07 | -8.8158E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.0236 | printed | Embodiment 4, table 4A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.78 | mm | 0.03 | printed | Embodiment 4, table 4A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 4, table 4A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.78 | mm | 0.03 | printed | Embodiment 4, table 4A in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | Embodiment 4, table 4A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.78 | mm | 0.03 | printed | Embodiment 4, table 4A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
