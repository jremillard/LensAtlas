# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6

- lens: US6982836B2/embodiment-8
- source: US6982836B2
- example: Embodiment 8, table 8A in text.md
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
| 1 | 5.94 | 2.8 | 31.4 | 1.04 | 22.65 | 21.4 | 13.07 | 0.8 | 5.49 |
| 2 | 18 | 3.2 | 10.7 | 12.97 | 10.72 | 9.47 | 9.35 | 4.52 | 5.49 |
| 3 | 56.6 | 3.6 | 3.4 | 21.24 | 2.45 | 1.2 | 12.65 | 1.22 | 5.49 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.804 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 28.04 | 5.83 | 1.48749 / 70.2 | element 2 |
| 3 | -125.705 | 0.1 | air |  |
| 4 | 25.307 | 4.04 | 1.7725 / 49.6 | element 3 |
| 5 | 90.627 | d5 | air |  |
| 6 | 72.399 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.728 | 2.61 | air |  |
| 8 | -16.628 | 3.45 | 1.84666 / 23.8 | element 5 |
| 9 | -6.057 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 49.892 | 0.29 | air |  |
| 11 | 22.629 | 1.85 | 1.65446 / 33.6 | element 7 |
| 12 | -74.164 | d12 | air |  |
| 13 | 12.902 | 2.46 | 1.43426 / 95 | element 8, asphere |
| 14 | -13.82 | 0.9 | 1.62588 / 35.7 | element 9 |
| 15 | -43.931 | d15 | air |  |
| 16 | 15.88 | 3 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -36.236 | 5.23 | air |  |
| 18 | 16.498 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 6.824 | 3 | 1.51742 / 52.4 | element 12 |
| 20 | 22.141 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | -1 | 1.1048E-05 | 0 |
| 16 | -1 | -6.3958E-05 | -1.0148E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 8, table 8A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.49 | mm | 0.03 | printed | Embodiment 8, table 8A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 8, table 8A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 5.49 | mm | 0.03 | printed | Embodiment 8, table 8A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 8, table 8A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 5.49 | mm | 0.03 | printed | Embodiment 8, table 8A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 13 is printed as 0.18229 x 10^-5, the very number of embodiment 6. It is left out
  here: with it light on the axis misses the focus by up to 0.4 mm, without it by 0.01 mm, and the
  related embodiments 9 to 11 print no A6 for this surface.
- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
