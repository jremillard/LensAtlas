# Zoom lens, 14 elements, 16.3 to 43.7 mm, f/4.1

- lens: US7106520B2/embodiment-8
- source: US7106520B2
- example: Embodiment 8, table 8 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.3 to 43.7
- f_number: 4.1
- half_field_deg: 42.2 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 14 elements
and 2 aspheric surfaces. The focal length is 16.3 to 43.7 mm at f/4.1, with a half field of 42.2 to
17.8 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | s8 | d15 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.3 | 4.1 | 42.2 | 54.81 | 53.21 | 2.66 | 15.4 | 37.22 |
| 2 | 22.59 | 4.1 | 32.5 | 32.14 | 30.54 | 5.71 | 12.34 | 41.85 |
| 3 | 31.9 | 4.1 | 23.9 | 15.38 | 13.78 | 10.5 | 7.55 | 47.89 |
| 4 | 43.7 | 4.1 | 17.8 | 5.01 | 3.41 | 15.76 | 2.3 | 55.9 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5 | 1.6 | 1.6968 / 55.5 | element 1 |
| 2 | 18.346 | 8.79 | air |  |
| 3 | 89.373 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 29.259 | 4.67 | air |  |
| 5 | 58.477 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 44.918 | 4.98 | air | asphere |
| 7 | 1012.5 | 2.6 | 1.84666 / 23.8 | element 4 |
| 8 | -108.664 | d8 | air |  |
| 9 | 104.8 | 2.1 | 1.48749 / 70.2 | element 5 |
| 10 | -508.34 | 0.2 | air |  |
| 11 | 63.95 | 3.7 | 1.497 / 81.6 | element 6 |
| 12 | -63.95 | 0.52 | air |  |
| 13 | 40.113 | 5.94 | 1.48749 / 70.2 | element 7 |
| 14 | -28.179 | 1.3 | 1.6727 / 32.1 | element 8 |
| 15 | -108.316 | d15 | air |  |
| 16 | -58.917 | 3.23 | 1.80518 / 25.4 | element 9 |
| 17 | -16.614 | 1.2 | 1.762 / 40.1 | element 10 |
| 18 | 75.438 | d18 | air |  |
| 19 | 278.456 | 0.1 | 1.52972 / 42.7 | element 11, asphere |
| 20 | 280 | 4.76 | 1.58913 / 61.2 | element 12 |
| 21 | -30.938 | 0.1 | air |  |
| 22 | 575.504 | 1.3 | 1.8061 / 33.3 | element 13 |
| 23 | 20.24 | 5.71 | 1.48749 / 70.2 | element 14 |
| 24 | -58.125 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -1.771E-05 | -4.591E-09 | -5.69E-11 |
| 19 | -1 | -1.193E-05 | 2.91E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.3 | mm | 0.0652 | printed | Embodiment 8, table 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.22 | mm | 0.14 | printed | Embodiment 8, table 8 in text.md |
| f_2 | focal length | position 2 | 22.59 | mm | 0.0904 | printed | Embodiment 8, table 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.85 | mm | 0.14 | printed | Embodiment 8, table 8 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | Embodiment 8, table 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.89 | mm | 0.14 | printed | Embodiment 8, table 8 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 8, table 8 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 55.9 | mm | 0.14 | printed | Embodiment 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
