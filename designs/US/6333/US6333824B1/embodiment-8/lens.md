# Zoom lens, 7 elements, 28.67 to 78.86 mm, f/4.6 to 12.7

- lens: US6333824B1/embodiment-8
- source: US6333824B1
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.67 to 78.86
- f_number: 4.6 to 12.7
- half_field_deg: 31.36 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 7 elements and 2 aspheric surfaces. The focal length is 28.67 to 78.86 mm at f/4.6 to
12.7, with a half field of 31.36 to 12.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 28.67 | 4.6 | 31.36 | 9.5127 | 8.31243 |
| 2 | 47.2 | 7.6 | 20.22 | 4.2 | 26.89056 |
| 3 | 78.86 | 12.7 | 12.4 | 0.9 | 58.62645 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.6299 | 1.2 | 1.79952 / 42.22 | element 1 |
| 2 | 1394.2381 | 0.2 | air |  |
| 3 | 22.9698 | 1.5 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 22.4541 | 3.4401 | air |  |
| 5 | 28.6292 | 1.2 | 1.72342 / 37.95 | element 3 |
| 6 | 11.0958 | 3.1401 | 1.58913 / 61.14 | element 4 |
| 7 | -11.0958 | 0.95 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -28.5717 | 0.3 | 1.5254 / 51.81 | element 5, asphere |
| 10 | -39.3868 | 2.0847 | 1.57501 / 41.5 | element 6 |
| 11 | -17.5385 | 3.5974 | air |  |
| 12 | -7.9193 | 1.3 | 1.72916 / 54.68 | element 7 |
| 13 | -29.8254 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.4953E-04 | -4.3594E-06 | -1.0576E-09 |
| 9 | -2.1815 | 1.3309E-04 | 1.6863E-06 | 1.0558E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.67 | mm | 0.115 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.31243 | mm | 0.17202 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 47.2 | mm | 0.189 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.89056 | mm | 0.2832 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 78.86 | mm | 0.315 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.62645 | mm | 0.47316 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
