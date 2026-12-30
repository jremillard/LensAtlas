# Zoom lens, 10 elements, 46.6 to 77.2 mm, f/4 to 6.7

- lens: US6208471B1/embodiment-2
- source: US6208471B1
- example: Embodiment 2, table 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.6 to 77.2
- f_number: 4 to 6.7
- half_field_deg: 36 to 24.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 46.6 to 77.2 mm at f/4 to 6.7, with a half
field of 36 to 24.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 46.6 | 4 | 36 | 13.7 | 18.19 |
| 2 | 55 | 4.7 | 32.1 | 9.24 | 29.06 |
| 3 | 77.2 | 6.7 | 24.4 | 2.12 | 57.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.139 | 2 | 1.67462 / 56.3 | element 1 |
| 2 | 18.75 | 5.45 | air |  |
| 3 | 183.47 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -189.958 | 0.1 | air |  |
| 5 | 50.422 | 3.2 | 1.67869 / 50.4 | element 3 |
| 6 | 100.237 | 5.38 | air |  |
| 7 | 19.345 | 3.2 | 1.67979 / 45.1 | element 4 |
| 8 | 25.567 | 10.72 | air |  |
| 9 | 33.918 | 3.25 | 1.51633 / 64.1 | element 5 |
| 10 | -34.653 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 429.717 | 1 | air |  |
| 12 | -296.889 | 2.2 | 1.73077 / 40.5 | element 7 |
| 13 | -30.123 | 1.2 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | -87.078 | 3.7 | 1.6 / 38.5 | element 8 |
| 16 | -25.061 | 1.22 | air |  |
| 17 | -42.796 | 1.6 | 1.78 / 51.9 | element 9 |
| 18 | -116.511 | 4.94 | air |  |
| 19 | -18.877 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -79.612 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 1.494E-05 | 3.467E-08 | 7.826E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Embodiment 2, table 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 18.19 | mm | 0.2796 | printed | Embodiment 2, table 2, in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 2, table 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.06 | mm | 0.33 | printed | Embodiment 2, table 2, in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Embodiment 2, table 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.8 | mm | 0.4632 | printed | Embodiment 2, table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
