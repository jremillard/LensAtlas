# Zoom lens, 19 elements, 18.69 to 270.83 mm, f/3.5 to 5.88

- lens: US9134512B2/embodiment-2
- source: US9134512B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.69 to 270.83
- f_number: 3.5 to 5.88
- half_field_deg: 36.16 to 2.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 4 aspheric surfaces. The focal length is 18.69 to 270.83 mm at
f/3.5 to 5.88, with a half field of 36.16 to 2.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.69 | 3.5 | 36.16 | 0.35 | 35.8 | 2.03 | 6.49 | 0.97 | 3 |
| 2 | 60.72 | 4.8 | 12.68 | 31.36 | 16.16 | 5.53 | 2.99 | 3.16 | 20.45 |
| 3 | 270.83 | 5.88 | 2.89 | 62.38 | 0.54 | 7.29 | 1.24 | 3.55 | 35.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.594 | 1.25 | 1.7495 / 35.3 | element 1 |
| 2 | 58.382 | 8.5 | 1.497 / 81.5 | element 2 |
| 3 | -543.881 | 0.12 | air |  |
| 4 | 56.65 | 5 | 1.497 / 81.5 | element 3 |
| 5 | 255.169 | d5 | air |  |
| 6 | 40.034 | 1.25 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 14.681 | 7.87 | air |  |
| 8 | -36.261 | 1.25 | 1.816 / 46.6 | element 5 |
| 9 | 40.861 | 0.15 | air |  |
| 10 | 29.123 | 4.5 | 1.84666 / 23.9 | element 6 |
| 11 | -53.894 | 1.25 | air |  |
| 12 | -26.719 | 1.25 | 1.7725 / 49.6 | element 7 |
| 13 | -703.034 | d13 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 24.464 | 3.31 | 1.64769 / 33.8 | element 8 |
| 16 | -301.124 | 0.1 | air | asphere |
| 17 | 39.789 | 1 | 1.80518 / 25.4 | element 9 |
| 18 | 14.477 | 5.28 | 1.51633 / 64.1 | element 10 |
| 19 | -41.259 | d19 | air |  |
| 20 | -23.416 | 2.3 | 1.80518 / 25.4 | element 11, asphere |
| 21 | -16.046 | 1 | 1.64 / 60.1 | element 12 |
| 22 | 126.554 | d22 | air |  |
| 23 | 148.132 | 3.5 | 1.48749 / 70.2 | element 13, asphere |
| 24 | -21.599 | 0.1 | air |  |
| 25 | -267.802 | 4.2 | 1.497 / 81.5 | element 14 |
| 26 | -17.543 | 1.25 | 1.84666 / 23.9 | element 15 |
| 27 | -113.528 | 0.1 | air |  |
| 28 | 77.73 | 3.2 | 1.85026 / 32.3 | element 16 |
| 29 | -43.144 | d29 | air |  |
| 30 | -584.224 | 2.5 | 1.80809 / 22.8 | element 17 |
| 31 | -39.009 | 1 | 1.816 / 46.6 | element 18 |
| 32 | 29.031 | d32 | air |  |
| 33 | -113.308 | 2 | 1.48749 / 70.2 | element 19 |
| 34 | -48.95 | 35.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.67557E-07 | 2.58408E-09 | -4.37755E-11 | 1.05064E-13 |
| 16 | 0 | 1.0681E-05 | 6.59227E-09 | -5.28137E-11 | 0 |
| 20 | 0 | 1.21078E-05 | 1.92087E-08 | -7.95974E-10 | 6.32E-12 |
| 23 | 0 | -2.62525E-05 | 2.74013E-08 | 6.20287E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.69 | mm | 0.0748 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 60.72 | mm | 0.243 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 270.83 | mm | 1.08 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
