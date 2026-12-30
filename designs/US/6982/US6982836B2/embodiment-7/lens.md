# Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6

- lens: US6982836B2/embodiment-7
- source: US6982836B2
- example: Embodiment 7, table 7A in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.94 to 56.6
- f_number: 2.8 to 3.6
- half_field_deg: 31.1 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 5.94 to 56.6 mm at f/2.8 to 3.6, with a half field of 31.1 to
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
| 1 | 5.94 | 2.8 | 31.1 | 0.8 | 22.1 | 21.4 | 13.25 | 0.8 | 6.63 |
| 2 | 18 | 3.2 | 10.6 | 12.78 | 10.12 | 9.42 | 9.51 | 4.54 | 6.63 |
| 3 | 56.6 | 3.6 | 3.4 | 21 | 1.9 | 1.2 | 12.63 | 1.43 | 6.63 |

d12 is the whole space behind surface 12. s12 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.615 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 27.26 | 5.68 | 1.48749 / 70.2 | element 2 |
| 3 | -157.966 | 0.1 | air |  |
| 4 | 24.989 | 3.87 | 1.72916 / 54.7 | element 3 |
| 5 | 85.363 | d5 | air |  |
| 6 | 34.274 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.331 | 2.83 | air |  |
| 8 | -12.862 | 3.36 | 1.84666 / 23.8 | element 5 |
| 9 | -5.753 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 62.11 | 0.3 | air |  |
| 11 | 24.942 | 1.82 | 1.64769 / 33.8 | element 7 |
| 12 | -48.037 | d12 | air |  |
| 13 | 12.987 | 2.32 | 1.43426 / 95 | element 8, asphere |
| 14 | -14.055 | 0.9 | 1.61293 / 37 | element 9 |
| 15 | -46.035 | d15 | air |  |
| 16 | 16.899 | 2.17 | 1.58913 / 61.2 | element 10, asphere |
| 17 | -36.362 | 5.23 | air |  |
| 18 | 13.818 | 0.9 | 1.84666 / 23.8 | element 11 |
| 19 | 6.479 | 2.33 | 1.51742 / 52.4 | element 12 |
| 20 | 21.067 | d20 | air |  |
| 21 | infinity | 1.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1 | -2.1889E-05 | 1.5575E-06 | -3.2228E-08 |
| 16 | -1 | -5.5786E-05 | 1.1336E-07 | -5.0252E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | Embodiment 7, table 7A in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.63 | mm | 0.03 | printed | Embodiment 7, table 7A in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 7, table 7A in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6.63 | mm | 0.03 | printed | Embodiment 7, table 7A in text.md |
| f_3 | focal length | position 3 | 56.6 | mm | 0.226 | printed | Embodiment 7, table 7A in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 6.63 | mm | 0.03 | printed | Embodiment 7, table 7A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm lies this far in front of surface 13.
- The table was read by an AI from the text of the patent and traced before it was taken.
