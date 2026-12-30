# Zoom lens, 12 elements, 5.07 to 29.81 mm, f/3.96 to 6.05

- lens: US8599491B2/example-3
- source: US8599491B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 29.81
- f_number: 3.96 to 6.05
- half_field_deg: 41.22 to 7.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 12 elements and 5 aspheric surfaces. The focal length is 5.07 to
29.81 mm at f/3.96 to 6.05, with a half field of 41.22 to 7.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.96 | 41.22 | 0.3 | 8.44 | 6.14 | 4.17 | 3.5 |
| 2 | 12.87 | 4.77 | 16.31 | 5.27 | 3.48 | 3.01 | 8.8 | 1.99 |
| 3 | 29.81 | 6.05 | 7.22 | 8.41 | 0.33 | 0.3 | 9.48 | 4.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.965 | 0.5 | 1.82115 / 24.06 | element 1 |
| 2 | 13.561 | 1.9 | air | asphere |
| 3 | infinity | 8.5 | 1.883 / 40.76 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 28.21 | 1.5 | 1.497 / 81.61 | element 2 |
| 6 | -21.607 | 0.1 | air |  |
| 7 | 21.753 | 1.33 | 1.6968 / 55.53 | element 3 |
| 8 | -33.615 | d8 | air |  |
| 9 | -29.517 | 0.3 | 1.8061 / 40.92 | element 4 |
| 10 | 5.594 | 1.09 | air | asphere |
| 11 | -38.904 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 7.621 | 1.2 | 1.92286 / 18.9 | element 6 |
| 13 | 49.043 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 5.642 | 0.89 | 1.52542 / 55.78 | element 7, asphere |
| 16 | 11.5 | d16 | air |  |
| 17 | 6.552 | 3.11 | 1.497 / 81.61 | element 8, asphere |
| 18 | -9.612 | 0.2 | air | asphere |
| 19 | 6.397 | 1.34 | 1.58144 / 40.75 | element 9 |
| 20 | 17849.043 | 0.5 | 1.80518 / 25.42 | element 10 |
| 21 | 4.181 | d21 | air |  |
| 22 | -10 | 0.5 | 1.84666 / 23.78 | element 11 |
| 23 | -24.983 | d23 | air |  |
| 24 | 50 | 1.44 | 1.834 / 37.16 | element 12 |
| 25 | -15 | 0.3 | air |  |
| 26 | infinity | 1.55 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.85824E-05 | 6.58595E-07 | -8.10558E-09 |
| 10 | 0 | -6.34676E-04 | -1.11374E-05 | 0 |
| 15 | 0 | -6.233E-04 | -1.35901E-05 | 0 |
| 17 | -0.3 | -4.25303E-04 | 2.0539E-05 | 0 |
| 18 | 0 | 9.11772E-04 | 2.30953E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.67 | mm | 0.036 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.87 | mm | 0.0515 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.67 | mm | 0.00668 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 29.81 | mm | 0.119 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.65 | mm | 0.0149 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.69735),
  `bf_2` (calculated 1.70609), `bf_3` (calculated 1.70322). The printed values are the sum of the
  last printed spaces, that is, the place of the image plane; the paraxial focus lies a few
  hundredths of a millimetre behind it, as usual for a best-focus image plane.
