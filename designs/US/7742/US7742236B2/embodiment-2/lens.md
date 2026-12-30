# Zoom lens, 6 elements, 6.35 to 19.14 mm, f/2.86 to 5.09

- lens: US7742236B2/embodiment-2
- source: US7742236B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.35 to 19.14
- f_number: 2.86 to 5.09
- half_field_deg: 29.55 to 10.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 6.35 to 19.14 mm at f/2.86 to 5.09, with a
half field of 29.55 to 10.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.35 | 2.86 | 29.55 | 19.245 | 4.26 | 2.922 |
| 2 | 12.56 | 3.98 | 16 | 6.555 | 10.294 | 2.309 |
| 3 | 19.14 | 5.09 | 10.65 | 1.681 | 15.738 | 2.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.618 / 63.4 | element 1 |
| 2 | 7.9837 | 2.114 | air |  |
| 3 | 12.533 | 1.7 | 1.583 / 29.2 | element 2, asphere |
| 4 | 25.5333 | d4 | air | asphere |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.4098 | 2.8 | 1.835 / 43 | element 3 |
| 7 | -7.1239 | 0.591 | 1.72825 / 28.3 | element 4 |
| 8 | 6.2129 | 0.6 | air |  |
| 9 | 7.7755 | 0.88 | 1.5247 / 56.2 | element 5, asphere |
| 10 | 6.8027 | d10 | air | asphere |
| 11 | -530.4451 | 1.65 | 1.5247 / 56.2 | element 6, asphere |
| 12 | -9.328 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.45847 / 67.8 |  |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 0.5 | 1.56882 / 56 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.42621E-05 | -1.55689E-06 | -1.75209E-08 | -5.96159E-09 |
| 4 | 0 | -2.37013E-04 | 9.96187E-07 | -2.90732E-07 | -2.39427E-10 |
| 9 | 0 | -3.52901E-03 | -5.41464E-04 | 6.74261E-05 | -4.9487E-06 |
| 10 | 0 | -6.67733E-04 | -3.67845E-04 | 6.78896E-05 | -3.17563E-06 |
| 11 | 0 | 7.98351E-04 | -6.52446E-05 | 5.47636E-06 | -1.66487E-07 |
| 12 | 0 | 1.46386E-03 | -7.31221E-05 | 5.57682E-06 | -1.71755E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.56 | mm | 0.0502 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.14 | mm | 0.0766 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them. The space 4 is the printed D4 plus the 0.3 that lies in front of the stop.
