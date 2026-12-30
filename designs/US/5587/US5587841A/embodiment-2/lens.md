# Zoom lens, 9 elements, 29 to 87.01 mm, f/3.6 to 9.3

- lens: US5587841A/embodiment-2
- source: US5587841A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87.01
- f_number: 3.6 to 9.3
- half_field_deg: 37.7 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 29 to 87.01 mm at f/3.6 to 9.3, with a half
field of 37.7 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 37.7 | 3.15 | 11.2 | 8.4 |
| 2 | 50 | 5.8 | 23.1 | 9.71 | 5.26 | 26.83 |
| 3 | 87.01 | 9.3 | 13.8 | 17.03 | 1.5 | 57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.225 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -124.612 | 0.1 | air |  |
| 3 | 256.743 | 2.44 | 1.804 / 46.6 | element 2 |
| 4 | -52.175 | d4 | air |  |
| 5 | -17.799 | 1.35 | 1.83481 / 42.7 | element 3 |
| 6 | 13.751 | 3.11 | 1.80518 / 25.4 | element 4 |
| 7 | -77.005 | 0.35 | air |  |
| 8 | 23.599 | 4.3 | 1.48749 / 70.2 | element 5 |
| 9 | -10.846 | 1.5 | 1.80518 / 25.4 | element 6 |
| 10 | -38.86 | 1.94 | air |  |
| 11 | 66.821 | 2.87 | 1.7432 / 49.3 | element 7 |
| 12 | -17.568 | 0.75 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -78.276 | 2.93 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -26.737 | 3.93 | air |  |
| 16 | -11.769 | 1.4 | 1.7725 / 49.6 | element 9 |
| 17 | 1905.68 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 4.8965E-05 | -1.3006E-08 | 1.1175E-09 |
| 14 | 0 | 5.1525E-05 | 1.276E-07 | 1.3519E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.4 | mm | 0.174 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.83 | mm | 0.3 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 87.01 | mm | 0.348 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57 | mm | 0.52206 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 10 is -38.860, the patent text has -36.860. Only with it
  do the printed focal lengths and back focus follow at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
