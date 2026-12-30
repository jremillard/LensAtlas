# Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6

- lens: US6982836B2/embodiment-3
- source: US6982836B2
- example: Embodiment 3, table 3A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 56
- f_number: 2.8 to 3.6
- half_field_deg: 31.4 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 3
aspheric surfaces. The focal length is 5.9 to 56 mm at f/2.8 to 3.6, with a half field of 31.4 to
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
| 1 | 5.9 | 2.8 | 31.4 | 1.13 | 21.95 | 21.25 | 13.19 | 0.8 | 3.91 |
| 2 | 18 | 3.2 | 10.6 | 13.06 | 10.02 | 9.32 | 9.5 | 4.48 | 3.91 |
| 3 | 56 | 3.6 | 3.4 | 21.18 | 1.9 | 1.2 | 12.62 | 1.36 | 3.91 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.042 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 27.472 | 5.82 | 1.43875 / 95 | element 2 |
| 3 | -120.611 | 0.1 | air |  |
| 4 | 25.064 | 3.78 | 1.72916 / 54.7 | element 3 |
| 5 | 81.239 | d5 | air |  |
| 6 | 100.057 | 1 | 1.8502 / 40.8 | element 4, asphere |
| 7 | 7.22 | 2.59 | air |  |
| 8 | -13.466 | 2.01 | 1.80518 / 25.4 | element 5 |
| 9 | -6.943 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 17.219 | 0.12 | air |  |
| 11 | 14.736 | 2.32 | 1.76182 / 26.5 | element 7 |
| 12 | -23.771 | d12 | air |  |
| 13 | 11.881 | 2.46 | 1.43426 / 95 | element 8, asphere |
| 14 | -11.599 | 1 | 1.60342 / 38 | element 9 |
| 15 | -50.091 | d15 | air |  |
| 16 | 15.761 | 3.08 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -32.685 | 6.44 | air |  |
| 18 | 21.123 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 6.908 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 51.36 | d20 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | -1.986E-05 | 3.505E-06 | -1.4359E-07 | 1.8922E-09 |
| 13 | -1 | 2.1211E-05 | 4.3985E-07 | 0 | 0 |
| 16 | -1 | -8.2687E-05 | 4.3301E-07 | -1.5115E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.0236 | printed | Embodiment 3, table 3A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 3.91 | mm | 0.03 | printed | Embodiment 3, table 3A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 3, table 3A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 3.91 | mm | 0.03 | printed | Embodiment 3, table 3A in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | Embodiment 3, table 3A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.91 | mm | 0.03 | printed | Embodiment 3, table 3A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
