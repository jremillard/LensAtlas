# Compact camera zoom lens with switching groups, 25-97 mm, embodiment 1

- lens: US6885507B2/embodiment-1
- source: US6885507B2
- example: Embodiment 1, table 1 in text.md
- type: compact camera zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24.84 to 97
- f_number: 4.8 to 13
- half_field_deg: 42 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by PENTAX Corporation from the patent "Zoom lens system which covers a
wide angle range". It has 7 elements and 3 aspheric surfaces. The focal length is 24.84 to 97 mm at
f/4.8 to 13, with a half field of 42 to 12.6 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 24.84 | 4.8 | 42 | 2.3 | 11.07 | 8 |
| 2 | 50 | 8.6 | 24 | 2.3 | 4.3 | 35.22 |
| 3 | 70 | 11.3 | 17.1 | 0.3 | 4.4 | 48.17 |
| 4 | 97 | 13 | 12.6 | 0.3 | 2.9 | 74.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.761 | 1 | 1.883 / 40.8 | element 1 |
| 2 | 15.21 | 3.2 | 1.7552 / 27.5 | element 2 |
| 3 | -36.554 | d3 | air |  |
| 4 | 13.453 | 3.3 | 1.497 / 81.6 | element 3 |
| 5 | -13.453 | 1 | 1.84666 / 23.8 | element 4 |
| 6 | -73.356 | 0.1 | air |  |
| 7 | 72.287 | 2.7 | 1.8044 / 39.6 | element 5 |
| 8 | -17.466 | d8 | air | stop, asphere |
| 9 | -46.466 | 2.64 | 1.80518 / 25.4 | element 6, asphere |
| 10 | -20.429 | 3.3 | air | asphere |
| 11 | -9.345 | 1.4 | 1.7725 / 49.6 | element 7 |
| 12 | -276.303 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.0068E-04 | -1.2015E-07 | 4.3187E-09 |
| 9 | 0 | 7.1344E-05 | 9.4889E-07 | 4.1374E-09 |
| 10 | 0 | -7.6954E-07 | 1.4457E-06 | -5.2533E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.84 | mm | 0.0994 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8 | mm | 0.4 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.22 | mm | 0.4 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.17 | mm | 0.4 | printed | Embodiment 1, table 1 in text.md |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | Embodiment 1, table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 74.03 | mm | 0.4 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is 0.40 mm behind surface 8.
- Between 50 and 70 mm the first two lens groups move closer together.
- The table was read by an AI from the text of the patent and traced before it was taken.
