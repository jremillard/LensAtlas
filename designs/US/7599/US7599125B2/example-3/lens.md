# Zoom lens, 10 elements, 5.06 to 17.87 mm, f/3.5 to 5.1

- lens: US7599125B2/example-3
- source: US7599125B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 17.87
- f_number: 3.5 to 5.1
- half_field_deg: 41.58 to 11.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having wide angle zoom
lens system". It has 10 elements and 7 aspheric surfaces. The focal length is 5.06 to 17.87 mm at
f/3.5 to 5.1, with a half field of 41.58 to 11.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.5 | 41.575 | 0.6 | 9.17 | 7.6 | 2.83 | 2.7 |
| 2 | 9.48 | 4.33 | 21.34 | 6.15 | 3.59 | 5.3 | 5.21 | 2.65 |
| 3 | 17.87 | 5.1 | 11.86 | 9.2 | 0.6 | 1 | 9.73 | 2.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.411 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 9 | 2.5 | air |  |
| 3 | infinity | 8.2 | 1.834 / 37.16 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 23.719 | 2.45 | 1.7433 / 49.33 | element 2, asphere |
| 6 | -13.462 | d6 | air | asphere |
| 7 | -12.333 | 0.7 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 31.79 | 0.35 | air | asphere |
| 9 | 192.258 | 1.8 | 1.92286 / 20.88 | element 4 |
| 10 | -13.872 | 0.6 | 1.883 / 40.76 | element 5 |
| 11 | -175.193 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.371 | 2.49 | 1.497 / 81.54 | element 6, asphere |
| 14 | -13.181 | 0.15 | air | asphere |
| 15 | 54.831 | 2.96 | 1.497 / 81.54 | element 7 |
| 16 | -12.842 | 0.15 | air |  |
| 17 | 9.595 | 2.98 | 1.497 / 81.54 | element 8 |
| 18 | -32.221 | 0.55 | 2.00069 / 25.46 | element 9 |
| 19 | 4.464 | d19 | air |  |
| 20 | 24.03 | 1.8 | 1.68893 / 31.16 | element 10 |
| 21 | -23.344 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.19694E-05 | 6.00438E-07 | 1.53861E-08 | 1.54759E-10 |
| 6 | 0 | 1.51443E-06 | 4.5656E-07 | 3.3003E-08 | -2.51577E-10 |
| 7 | 0 | 1.5484E-04 | 9.42798E-06 | -2.5722E-07 | -2.6192E-10 |
| 8 | 0 | 4.95303E-05 | 2.87644E-06 | 6.73812E-07 | -3.11395E-08 |
| 13 | 0 | -8.69262E-04 | -3.62744E-06 | -1.10037E-06 | -1.0077E-07 |
| 14 | 0 | -1.5409E-04 | 7.57294E-06 | -2.53811E-06 | -1.37217E-08 |
| 21 | 0 | -2.73852E-04 | 1.78364E-05 | -1.06297E-06 | 2.35404E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.23 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.575 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.48 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.17 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.87 | mm | 0.0715 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.20873), `bf_2` (calculated 4.14764): printed BF is the
  sum of the printed spacings (plates t/n); paraxial focus differs by about 0.02-0.03.
