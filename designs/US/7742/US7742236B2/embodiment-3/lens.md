# Zoom lens, 7 elements, 6.35 to 20.92 mm, f/2.8 to 5.3

- lens: US7742236B2/embodiment-3
- source: US7742236B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.35 to 20.92
- f_number: 2.8 to 5.3
- half_field_deg: 29.55 to 9.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 6 aspheric surfaces. The focal length is 6.35 to 20.92 mm at f/2.8 to 5.3, with a half
field of 29.55 to 9.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.35 | 2.8 | 29.55 | 19.498 | 4.871 | 2.605 |
| 2 | 13.45 | 4.05 | 14.98 | 5.889 | 12.082 | 2.37 |
| 3 | 20.92 | 5.3 | 9.76 | 1.22 | 19.182 | 2.572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.62041 / 60.3 | element 1 |
| 2 | 7.4389 | 2.589 | air |  |
| 3 | 16.0265 | 1.7 | 1.583 / 29.2 | element 2, asphere |
| 4 | 48.5052 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 11.9229 | 1 | 1.84666 / 23.8 | element 3 |
| 7 | 12.2152 | 0.1 | air |  |
| 8 | 5.9316 | 3.068 | 1.835 / 43 | element 4 |
| 9 | -6.4249 | 1.196 | 1.72825 / 28.3 | element 5 |
| 10 | 6.365 | 0.644 | air |  |
| 11 | 24.5917 | 0.88 | 1.5247 / 56.2 | element 6, asphere |
| 12 | 18.5252 | d12 | air | asphere |
| 13 | 63.7441 | 1.65 | 1.5247 / 56.2 | element 7, asphere |
| 14 | -10.4807 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.45847 / 67.8 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.5 | 1.56882 / 56 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.52632E-05 | -4.47801E-06 | 1.14446E-08 | 4.94698E-09 |
| 4 | 0 | -1.40723E-04 | -5.68029E-06 | 4.18709E-08 | 3.68421E-09 |
| 11 | 0 | -6.55553E-03 | -3.85862E-05 | -1.34483E-05 | 3.43626E-06 |
| 12 | 0 | -3.72742E-03 | 1.0061E-04 | 8.6567E-06 | 1.80242E-06 |
| 13 | 0 | 4.30598E-04 | -1.67363E-04 | 1.2565E-05 | -3.06367E-07 |
| 14 | 0 | 1.02706E-03 | -1.93241E-04 | 1.36615E-05 | -3.19208E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.45 | mm | 0.0538 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 20.92 | mm | 0.0837 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.072 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.03 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.03 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
