# Zoom lens, 14 elements, 16.3 to 43.7 mm, f/4.1

- lens: US7106520B2/embodiment-7
- source: US7106520B2
- example: Embodiment 7, table 7 in text.md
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
| 1 | 16.3 | 4.1 | 42.2 | 55.54 | 53.94 | 2.35 | 15.4 | 37.2 |
| 2 | 22.6 | 4.1 | 32.4 | 32.6 | 31 | 5.33 | 12.42 | 41.84 |
| 3 | 31.9 | 4.1 | 23.8 | 15.6 | 14 | 10.05 | 7.69 | 47.79 |
| 4 | 43.7 | 4.1 | 17.8 | 5 | 3.4 | 15.45 | 2.3 | 55.44 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.603 | 1.6 | 1.6968 / 55.5 | element 1 |
| 2 | 18.301 | 9.2 | air |  |
| 3 | 115.695 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 31.88 | 3.86 | air |  |
| 5 | 55.465 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 43.39 | 5.56 | air | asphere |
| 7 | 561.84 | 2.65 | 1.84666 / 23.8 | element 4 |
| 8 | -118.851 | d8 | air |  |
| 9 | 125.769 | 2.07 | 1.48749 / 70.2 | element 5 |
| 10 | -335.866 | 0.2 | air |  |
| 11 | 60.094 | 3.65 | 1.497 / 81.6 | element 6 |
| 12 | -60.094 | 0.4 | air |  |
| 13 | 38.011 | 5.93 | 1.48749 / 70.2 | element 7 |
| 14 | -29.48 | 1.3 | 1.6727 / 32.1 | element 8 |
| 15 | -144.045 | d15 | air |  |
| 16 | -60.055 | 3.05 | 1.80518 / 25.4 | element 9 |
| 17 | -16.694 | 1.2 | 1.762 / 40.1 | element 10 |
| 18 | 74.773 | d18 | air |  |
| 19 | -1915.812 | 0.1 | 1.52972 / 42.7 | element 11, asphere |
| 20 | -1915.812 | 4.76 | 1.58913 / 61.2 | element 12 |
| 21 | -31.027 | 0.1 | air |  |
| 22 | 236.582 | 1.3 | 1.8061 / 33.3 | element 13 |
| 23 | 19.571 | 5.88 | 1.48749 / 70.2 | element 14 |
| 24 | -56.464 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -1.734E-05 | -2.7573E-09 | -5.6998E-11 |
| 19 | -1 | -1.0443E-05 | 1.6453E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.3 | mm | 0.0652 | printed | Embodiment 7, table 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.2 | mm | 0.14 | printed | Embodiment 7, table 7 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 7, table 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.84 | mm | 0.14 | printed | Embodiment 7, table 7 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | Embodiment 7, table 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.79 | mm | 0.14 | printed | Embodiment 7, table 7 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 7, table 7 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 55.44 | mm | 0.14 | printed | Embodiment 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
