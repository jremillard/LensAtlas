# Zoom lens, 10 elements, 5.096 to 58.731 mm, f/3.266 to 6.300

- lens: US8284496B2/lens-table-2
- source: US8284496B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.096 to 58.731
- f_number: 3.266 to 6.300
- half_field_deg: 37.73 to 3.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.096 to
58.731 mm at f/3.266 to 6.300, with a half field of 37.73 to 3.78 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.096 | 3.266 | 37.73 | 0.300 | 12.583 | 3.168 | 4.542 |
| 2 | 17.159 | 5.452 | 12.62 | 9.861 | 6.212 | 13.824 | 3.904 |
| 3 | 50.642 | 6.082 | 4.365 | 20.323 | 2.035 | 16.761 | 5.008 |
| 4 | 58.731 | 6.300 | 3.78 | 21.131 | 1.598 | 17.730 | 3.935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8522 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 16.6388 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -235.3898 | d3 | air | asphere |
| 4 | 365.1222 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 5.6598 | 2.5701 | air |  |
| 6 | 26151.9145 | 0.7 | 1.7425 / 49.27 | element 4, asphere |
| 7 | 8.1614 | 0.7164 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 13.5155 | 0.3 | air | asphere |
| 9 | 11.2152 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 28.4287 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 6.0735 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -16.2836 | 0.14 | air | asphere |
| 14 | 5.7093 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -8.5126 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 3.5665 | d16 | air |  |
| 17 | 15198.3952 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -10.6465 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.44752E-06 | -7.6508E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -5.95515E-04 | 1.04365E-05 | -3.2554E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -7.36856E-04 | 5.17862E-06 | 0 | 0 | 0 |
| 8 | 0 | -7.36856E-04 | 5.17862E-06 | 0 | 0 | 0 |
| 12 | 0 | -3.15931E-04 | -1.13586E-05 | 9.9438E-07 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 4.76102E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 17 | 0 | -1.6779E-05 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | 1.45469E-05 | -1.9851E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.096 | mm | 0.0204 | printed | lens table of Lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.979 | mm | 0.0239 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 17.159 | mm | 0.0686 | printed | lens table of Lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.341 | mm | 0.0214 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 50.642 | mm | 0.203 | printed | lens table of Lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.446 | mm | 0.0258 | printed | lens table of Lens table 2 in text.md |
| f_4 | focal length | position 4 | 58.731 | mm | 0.235 | printed | lens table of Lens table 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.373 | mm | 0.0215 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 7 and 8 are printed with the same A4 and A6 and without an A8. An earlier version of this
  file had the A8 of surface 7 of table 8 here.
- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
