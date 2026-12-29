# Zoom lens, 8 elements, 28.981 to 108.284 mm, f/4.96 to 13.6

- lens: US6906869B2/example-11
- source: US6906869B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.981 to 108.284
- f_number: 4.96 to 13.6
- half_field_deg: 36.8 to 11.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 28.981 to 108.284 mm at f/4.96
to 13.6, with a half field of 36.8 to 11.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.981 | 4.96 | 36.805 | 13.44 | 6.757484 |
| 2 | 56.145 | 8.2 | 21.34 | 5.5 | 33.607861 |
| 3 | 108.284 | 13.6 | 11.365 | 1.42 | 85.132974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.316 | 1.41 | 1.804 / 46.57 | element 1 |
| 2 | 1210.168 | 0.2 | air |  |
| 3 | 37.277 | 2 | 1.58423 / 30.49 | element 2 |
| 4 | 78.092 | 0.98 | air | asphere |
| 5 | -107.095 | 1.2 | 1.804 / 46.57 | element 3 |
| 6 | 35.696 | 4.25 | 1.48749 / 70.23 | element 4 |
| 7 | -19.642 | 0.2 | air |  |
| 8 | 27.082 | 4.46 | 1.497 / 81.54 | element 5 |
| 9 | -15.325 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -40.229 | 2 | 1.58423 / 30.49 | element 6, asphere |
| 12 | -39.604 | 0.2 | air |  |
| 13 | -229.338 | 2.3 | 1.54814 / 45.79 | element 7 |
| 14 | -34.679 | 4.26 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -99.999 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -4.668 | 1.4462E-04 | 6.61037E-07 | 1.17448E-08 | -1.23594E-10 |
| 11 | -52.948 | -3.73259E-05 | 1.30497E-06 | -1.00828E-08 | 7.86467E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.981 | mm | 0.116 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.75 | mm | 0.027 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 56.145 | mm | 0.225 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.62 | mm | 0.134 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 108.284 | mm | 0.433 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.18 | mm | 0.341 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
