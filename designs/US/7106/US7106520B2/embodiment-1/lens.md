# Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.8

- lens: US7106520B2/embodiment-1
- source: US7106520B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.4 to 43.7
- f_number: 4 to 5.8
- half_field_deg: 42.1 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 13 elements
and 2 aspheric surfaces. The focal length is 16.4 to 43.7 mm at f/4 to 5.8, with a half field of
42.1 to 17.9 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d8 | s8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4 | 42.1 | 44.25 | 42.75 | 3.2 | 15.4 | 37.34 |
| 2 | 22.6 | 4.3 | 32.5 | 26.33 | 24.83 | 6.43 | 12.16 | 42.79 |
| 3 | 32 | 4.9 | 23.9 | 12.94 | 11.44 | 11.29 | 7.3 | 50.61 |
| 4 | 43.7 | 5.8 | 17.9 | 4.9 | 3.4 | 16.19 | 2.4 | 60.76 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1.62 | 1.7725 / 49.6 | element 1 |
| 2 | 16 | 9.96 | air |  |
| 3 | 430.16 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 24.75 | 2.02 | air |  |
| 5 | 32.579 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 29.99 | 4.86 | air | asphere |
| 7 | 90.458 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | -198.474 | d8 | air |  |
| 9 | 50.501 | 2.72 | 1.48749 / 70.2 | element 5 |
| 10 | -50.501 | 1.78 | air |  |
| 11 | 39.866 | 4.43 | 1.48749 / 70.2 | element 6 |
| 12 | -21.7 | 1.3 | 1.64769 / 33.8 | element 7 |
| 13 | -70.28 | d13 | air |  |
| 14 | -54.61 | 2.35 | 1.80518 / 25.4 | element 8 |
| 15 | -17.593 | 1.4 | 1.762 / 40.1 | element 9 |
| 16 | 110 | d16 | air |  |
| 17 | 122.122 | 0.24 | 1.52972 / 42.7 | element 10, asphere |
| 18 | 133.3 | 4.56 | 1.61272 / 58.7 | element 11 |
| 19 | -29.61 | 0.2 | air |  |
| 20 | -552.04 | 1.3 | 1.8061 / 33.3 | element 12 |
| 21 | 21.243 | 5.34 | 1.48749 / 70.2 | element 13 |
| 22 | -70.28 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.5E-05 | -1.31E-08 | -1.13E-10 |
| 17 | -1 | -1.62E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.34 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.79 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.61 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 1, table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 60.76 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 6 is printed as 0.25000 x 10^-4; the minus sign is lost: with it light on the axis
  comes together, with the printed sign it misses by up to 14 mm, and all the other embodiments have
  a negative A4 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
