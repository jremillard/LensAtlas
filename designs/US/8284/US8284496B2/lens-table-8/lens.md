# Zoom lens, 10 elements, 5.086 to 58.890 mm, f/3.251 to 6.300

- lens: US8284496B2/lens-table-8
- source: US8284496B2
- example: Lens table 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.086 to 58.890
- f_number: 3.251 to 6.300
- half_field_deg: 37.81 to 3.849
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length is 5.086 to
58.890 mm at f/3.251 to 6.300, with a half field of 37.81 to 3.849 degrees. The table gives 4
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.086 | 3.251 | 37.81 | 0.300 | 15.630 | 3.139 | 4.542 |
| 2 | 17.170 | 5.452 | 12.85 | 8.860 | 7.390 | 13.840 | 3.894 |
| 3 | 50.691 | 6.226 | 4.46 | 19.305 | 2.493 | 16.991 | 4.542 |
| 4 | 58.890 | 6.300 | 3.849 | 20.143 | 1.796 | 17.739 | 3.879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8964 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 16.5301 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -1470.7525 | d3 | air | asphere |
| 4 | 89.7363 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.4923 | 3.0472 | air |  |
| 6 | 3533.2262 | 0.7 | 1.77377 / 47.17 | element 4, asphere |
| 7 | 6.4369 | 0.2 | air | asphere |
| 8 | 6.5171 | 0.85 | 1.72151 / 29.23 | element 5, asphere |
| 9 | 12.7331 | 0.3 | air | asphere |
| 10 | 9.7949 | 1.79 | 1.92286 / 18.9 | element 6 |
| 11 | 18.3686 | d11 | air |  |
| 12 | infinity | -0.1 | air | stop |
| 13 | 5.9399 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 14 | -16.8713 | 0.14 | air | asphere |
| 15 | 6.5405 | 1.88 | 1.497 / 81.54 | element 8 |
| 16 | -8.479 | 0.39 | 1.61293 / 37 | element 9 |
| 17 | 3.6221 | d17 | air |  |
| 18 | 126339.7743 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 19 | -10.9935 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.34805E-06 | -2.36501E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -1.21192E-04 | -2.12253E-05 | 2.33239E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -1.79232E-03 | -2.61352E-05 | 6.28232E-07 | 0 | 0 |
| 8 | 0 | -2.16063E-03 | 0 | 0 | 0 | 0 |
| 9 | 0 | -4.97586E-04 | 0 | 0 | 0 | 0 |
| 13 | 0 | -3.96232E-04 | -1.62403E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 14 | 0 | 3.81327E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 18 | 0 | 1.0064E-05 | -8.5746E-07 | 0 | 0 | 0 |
| 19 | 0 | -3.00176E-05 | -2.64213E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.086 | mm | 0.0203 | printed | lens table of Lens table 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.980 | mm | 0.0239 | printed | lens table of Lens table 8 in text.md |
| f_2 | focal length | position 2 | 17.170 | mm | 0.0687 | printed | lens table of Lens table 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.332 | mm | 0.0213 | printed | lens table of Lens table 8 in text.md |
| f_3 | focal length | position 3 | 50.691 | mm | 0.203 | printed | lens table of Lens table 8 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.980 | mm | 0.0239 | printed | lens table of Lens table 8 in text.md |
| f_4 | focal length | position 4 | 58.890 | mm | 0.236 | printed | lens table of Lens table 8 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.317 | mm | 0.0213 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
