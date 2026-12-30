# Zoom lens, 7 elements, 6.35 to 23.92 mm, f/2.82 to 5.75

- lens: US7742236B2/embodiment-4
- source: US7742236B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.35 to 23.92
- f_number: 2.82 to 5.75
- half_field_deg: 29.55 to 8.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 6 aspheric surfaces. The focal length is 6.35 to 23.92 mm at f/2.82 to 5.75, with a
half field of 29.55 to 8.56 degrees. The table gives 3 positions.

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
| 1 | 6.35 | 2.82 | 29.55 | 22.255 | 4.96 | 2.79 |
| 2 | 14.35 | 4.17 | 14.08 | 6.046 | 12.784 | 2.57 |
| 3 | 23.92 | 5.75 | 8.56 | 0.7 | 21.661 | 2.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.64 / 60.2 | element 1 |
| 2 | 8.0826 | 2.718 | air |  |
| 3 | 16.5909 | 1.7 | 1.583 / 29.2 | element 2, asphere |
| 4 | 49.6574 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 11.697 | 1 | 1.92286 / 20.9 | element 3 |
| 7 | 11.9641 | 0.1 | air |  |
| 8 | 5.901 | 2.747 | 1.835 / 43 | element 4 |
| 9 | -6.9283 | 1.3 | 1.72825 / 28.3 | element 5 |
| 10 | 6.1689 | 0.7 | air |  |
| 11 | 20.4847 | 0.88 | 1.5247 / 56.2 | element 6, asphere |
| 12 | 16.0271 | d12 | air | asphere |
| 13 | 105.7847 | 1.65 | 1.5247 / 56.2 | element 7, asphere |
| 14 | -10.6161 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.45847 / 67.8 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.5 | 1.56883 / 56 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.60624E-06 | 1.33371E-06 | -2.0256E-07 | 5.38341E-09 |
| 4 | 0 | -1.61223E-04 | 6.12516E-07 | -1.90465E-07 | 4.8729E-09 |
| 11 | 0 | -5.92328E-03 | -2.40059E-04 | 3.70864E-05 | -1.27085E-06 |
| 12 | 0 | -3.23829E-03 | -1.17206E-04 | 5.55108E-05 | -2.21768E-06 |
| 13 | 0 | 5.50747E-04 | -1.56514E-04 | 1.2388E-05 | -3.00326E-07 |
| 14 | 0 | 1.15374E-03 | -1.84247E-04 | 1.36615E-05 | -3.19208E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 14.35 | mm | 0.0574 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 23.92 | mm | 0.0957 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.064 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.03 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
