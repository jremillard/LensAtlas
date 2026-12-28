# Zoom lens, 13 elements, 4.43 to 6.52 mm, f/3.33 to 3.76

- lens: US10073254B2/embodiment-1
- source: US10073254B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.43 to 6.52
- f_number: 3.33 to 3.76
- half_field_deg: 36.31 to 29.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 4.43 to 6.52 mm
at f/3.33 to 3.76, with a half field of 36.31 to 29.69 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 3.33 | 36.31 | 0.41 | 26.9 | 1.85 | 2.89 | 7 |
| 2 | 11.43 | 4.44 | 18.72 | 8.98 | 12.62 | 2.16 | 5.36 | 13.7 |
| 3 | 167.3 | 7.1 | 1.33 | 34.18 | 0.98 | 5.04 | 23.53 | 2.75 |
| 4 | 80 | 5.43 | 2.77 | 31.47 | 2.31 | 5.54 | 9.96 | 15.73 |
| 5 | 6.52 | 3.76 | 29.69 | 2.78 | 19.29 | 1.99 | 3.72 | 9.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.031 | 0.9 | 1.91082 / 35.3 | element 1 |
| 2 | 27.319 | 4 | 1.497 / 81.5 | element 2 |
| 3 | -647.598 | 0.05 | air |  |
| 4 | 27.628 | 3.17 | 1.59282 / 68.6 | element 3 |
| 5 | 221.133 | d5 | air |  |
| 6 | 309.173 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 6.139 | 3.41 | air |  |
| 8 | -20.94 | 0.35 | 1.7725 / 49.6 | element 5 |
| 9 | 20.94 | 0.05 | air |  |
| 10 | 12.285 | 1.65 | 1.92286 / 18.9 | element 6 |
| 11 | 76.271 | d11 | air |  |
| 12 | infinity | -0.6 | air |  |
| 13 | 6.756 | 1.97 | 1.4971 / 81.6 | element 7, asphere |
| 14 | 92.164 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 9.46 | 0.4 | 2.00069 / 25.5 | element 8 |
| 17 | 6.646 | 0.3 | air |  |
| 18 | 10.011 | 1.71 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -77.597 | 0.1 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -19.98 | 0.4 | 1.48749 / 70.2 | element 10 |
| 22 | 8.848 | 0.9 | 1.51742 / 52.4 | element 11 |
| 23 | 19.646 | d23 | air |  |
| 24 | 14.461 | 3.5 | 1.5316 / 55.8 | element 12, asphere |
| 25 | -14.795 | 0.05 | air |  |
| 26 | -19.858 | 0.5 | 1.95906 / 17.5 | element 13 |
| 27 | -34.535 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.0977429 | -2.05823E-05 | 3.53721E-06 | -9.26502E-07 |
| 14 | 0 | 3.45712E-04 | -1.45454E-05 | -7.34924E-07 |
| 18 | -2.66556 | 1.11848E-03 | -2.96183E-05 | -4.65797E-07 |
| 19 | 0 | 9.88118E-04 | -2.7371E-06 | 0 |
| 24 | -1.26846 | -7.7055E-06 | -2.5421E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.66 | mm | 0.0346 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.43 | mm | 0.0457 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.36 | mm | 0.0614 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 167.3 | mm | 0.669 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.41 | mm | 0.0837 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 80 | mm | 0.32 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 17.39 | mm | 0.0696 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 6.52 | mm | 0.0261 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 11.08 | mm | 0.0443 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
