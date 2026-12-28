# Zoom lens, 13 elements, 4.43 to 6.68 mm, f/3.15 to 3.5

- lens: US10073254B2/embodiment-3
- source: US10073254B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.43 to 6.68
- f_number: 3.15 to 3.5
- half_field_deg: 36.3 to 29.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 4.43 to 6.68 mm
at f/3.15 to 3.5, with a half field of 36.3 to 29.11 degrees. The table gives 5 positions.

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
| 1 | 4.43 | 3.15 | 36.3 | 0.96 | 23.96 | 1.85 | 1.87 | 8.58 |
| 2 | 12.23 | 4.15 | 17.58 | 9.62 | 9.83 | 1.55 | 3.84 | 16.99 |
| 3 | 167.3 | 7.1 | 1.33 | 33.46 | 0.98 | 8.65 | 25.82 | 4.8 |
| 4 | 78.77 | 5.16 | 2.82 | 30.96 | 2.09 | 8.3 | 11.81 | 18.17 |
| 5 | 6.68 | 3.5 | 29.11 | 3.36 | 16.36 | 1.78 | 2.48 | 11.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.22 | 0.9 | 1.91082 / 35.3 | element 1 |
| 2 | 26.809 | 4.2 | 1.497 / 81.5 | element 2 |
| 3 | -561.206 | 0.05 | air |  |
| 4 | 27.232 | 3.3 | 1.59282 / 68.6 | element 3 |
| 5 | 249.179 | d5 | air |  |
| 6 | -567.803 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 6.047 | 3.41 | air |  |
| 8 | -19.44 | 0.35 | 1.7725 / 49.6 | element 5 |
| 9 | 19.44 | 0.05 | air |  |
| 10 | 12.13 | 1.65 | 1.92286 / 18.9 | element 6 |
| 11 | 94.339 | d11 | air |  |
| 12 | infinity | -0.6 | air |  |
| 13 | 7.314 | 2.03 | 1.4971 / 81.6 | element 7, asphere |
| 14 | 57.908 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 9.256 | 0.4 | 2.00069 / 25.5 | element 8 |
| 17 | 6.764 | 0.35 | air |  |
| 18 | 11.989 | 2 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -54.486 | 0.1 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -13.566 | 0.4 | 1.48749 / 70.2 | element 10 |
| 22 | 11.911 | 1.5 | 1.51742 / 52.4 | element 11 |
| 23 | -48.873 | d23 | air |  |
| 24 | 18.985 | 3.5 | 1.5316 / 55.8 | element 12, asphere |
| 25 | -12.965 | 0.05 | air |  |
| 26 | -13.794 | 0.5 | 1.95906 / 17.5 | element 13 |
| 27 | -21.357 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.0142527 | -2.67758E-05 | -5.2128E-06 | -5.49474E-07 |
| 14 | 0 | 4.38468E-04 | -2.46625E-05 | -2.30508E-07 |
| 18 | -1.8104 | 1.22671E-03 | -1.87544E-05 | 8.55101E-08 |
| 19 | 0 | 9.61999E-04 | 6.46407E-06 | 0 |
| 24 | -3.95679 | 4.74186E-05 | -3.29907E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.24 | mm | 0.041 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.23 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.65 | mm | 0.0746 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 167.3 | mm | 0.669 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.46 | mm | 0.0837 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 78.77 | mm | 0.315 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 19.83 | mm | 0.0793 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 6.68 | mm | 0.0267 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 13.26 | mm | 0.053 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
