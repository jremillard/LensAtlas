# Zoom lens, 6 elements, 6.35 mm, f/4.63

- lens: US7742236B2/embodiment-2
- source: US7742236B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.35
- f_number: 4.63
- half_field_deg: 29.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 6.35 mm at f/4.63, with a half field of 29.55
degrees.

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
- Half field: 29.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.618 / 63.4 | element 1 |
| 2 | 7.9837 | 2.114 | air |  |
| 3 | 12.533 | 1.7 | 1.583 / 29.2 | element 2, asphere |
| 4 | 25.5333 | 19.245 | air | asphere |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.4098 | 2.8 | 1.835 / 43 | element 3 |
| 7 | -7.1239 | 0.591 | 1.72825 / 28.3 | element 4 |
| 8 | 6.2129 | 0.6 | air |  |
| 9 | 7.7755 | 0.88 | 1.5247 / 56.2 | element 5, asphere |
| 10 | 6.8027 | 4.26 | air | asphere |
| 11 | -530.4451 | 1.65 | 1.5247 / 56.2 | element 6, asphere |
| 12 | -9.328 | 2.922 | air | asphere |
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
| f | focal length |  | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
