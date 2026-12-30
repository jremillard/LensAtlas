# Zoom lens, 5 elements, 28 to 70 mm, f/5.3 to 12.5

- lens: US6297914B1/embodiment-3
- source: US6297914B1
- example: Embodiment 3, table 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 5.3 to 12.5
- half_field_deg: 36.8 to 17.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 28 to 70 mm at f/5.3 to 12.5, with a half
field of 36.8 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28 | 5.3 | 36.8 | 7.75 | 9.66 |
| 2 | 45 | 8.3 | 25.7 | 3.9 | 25.93 |
| 3 | 70 | 12.5 | 17.3 | 1.64 | 49.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.428 | 2.4 | 1.83379 / 31.5 | element 1 |
| 2 | 52.444 | 1.64 | air |  |
| 3 | 18.199 | 2.6 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 17.604 | 1.21 | air |  |
| 5 | 20.281 | 4.2 | 1.51633 / 64.1 | element 3 |
| 6 | -9.047 | 0.75 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -28.008 | 2.6 | 1.58547 / 29.9 | element 4, asphere |
| 9 | -14.804 | 3.23 | air |  |
| 10 | -7.503 | 1.4 | 1.83481 / 42.7 | element 5 |
| 11 | -31.594 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.723E-04 | -4.702E-06 | -1.304E-07 |
| 8 | 0 | 1.418E-04 | 4.133E-07 | 3.673E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 3, table 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.66 | mm | 0.168 | printed | Embodiment 3, table 3, in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Embodiment 3, table 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.93 | mm | 0.27 | printed | Embodiment 3, table 3, in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 3, table 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.86 | mm | 0.42 | printed | Embodiment 3, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
