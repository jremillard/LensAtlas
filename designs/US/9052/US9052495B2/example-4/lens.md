# Zoom lens, 15 elements, 10.3 to 21.34 mm, f/3.5 to 4.6

- lens: US9052495B2/example-4
- source: US9052495B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 21.34
- f_number: 3.5 to 4.6
- half_field_deg: 52.98 to 32.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus including the
same". It has 15 elements and 6 aspheric surfaces. The focal length is 10.3 to 21.34 mm at f/3.5 to
4.6, with a half field of 52.98 to 32.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 52.98 | 21.14 | 1 | 8.92 | 35 |
| 2 | 15 | 4.6 | 42.32 | 9.36 | 4.7 | 5.54 | 41.57 |
| 3 | 21.34 | 4.6 | 32.62 | 2 | 8.26 | 1.64 | 51.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -372.367 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 16.35 | 3.58 | air |  |
| 3 | 21.886 | 2 | 1.6404 / 18.9 | element 2, asphere |
| 4 | 19.097 | 11.45 | air | asphere |
| 5 | -72.041 | 1.31 | 1.65844 / 50.9 | element 3 |
| 6 | 21.824 | 0.32 | air |  |
| 7 | 22.608 | 4.56 | 1.84666 / 23.8 | element 4 |
| 8 | 65.598 | d8 | air |  |
| 9 | 93.4 | 1.41 | 1.91082 / 35.3 | element 5 |
| 10 | 10.96 | 3.39 | 1.61293 / 37 | element 6 |
| 11 | -112.95 | 2 | air |  |
| 12 | infinity | 1.21 | air | stop |
| 13 | 23.513 | 3.02 | 1.51742 / 52.4 | element 7 |
| 14 | -22.43 | d14 | air |  |
| 15 | -55.811 | 0.8 | 1.883 / 40.8 | element 8 |
| 16 | 32.04 | 0.15 | air |  |
| 17 | 24.611 | 2.25 | 1.84666 / 23.8 | element 9 |
| 18 | 92.214 | d18 | air |  |
| 19 | 31.37 | 4.32 | 1.48749 / 70.2 | element 10 |
| 20 | -17.201 | 1 | 1.80518 / 25.4 | element 11 |
| 21 | 25.438 | 0.2 | air |  |
| 22 | 28.353 | 2.39 | 1.6404 / 18.9 | element 12, asphere |
| 23 | -226.849 | 0.29 | air | asphere |
| 24 | -142.155 | 3.99 | 1.48749 / 70.2 | element 13 |
| 25 | -17.985 | 0.15 | air |  |
| 26 | 60.79 | 1 | 1.5311 / 55.9 | element 14 |
| 27 | 16.576 | 0.05 | air |  |
| 28 | 16.576 | 6.14 | 1.48749 / 70.2 | element 15 |
| 29 | -143.986 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.94704E-05 | -5.82827E-08 | 8.40205E-11 | -6.6591E-14 | 2.46886E-17 |
| 3 | 0 | 5.60878E-05 | -7.60144E-08 | -4.65255E-11 | -6.09475E-13 | -1.77724E-15 |
| 4 | 0 | 6.28598E-05 | 1.26549E-07 | -1.4628E-09 | -1.42785E-12 | 5.23282E-15 |
| 22 | 0 | 1.05153E-05 | 2.20969E-07 | -5.59498E-10 | -4.5298E-11 | -2.54116E-13 |
| 23 | 0 | 6.18289E-06 | 9.01131E-09 | 1.64368E-09 | 2.05006E-11 | -1.01968E-12 |
| 29 | 0 | 2.90768E-05 | -5.88992E-08 | 2.76267E-09 | -2.84468E-11 | 1.22038E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.57 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.34 | mm | 0.0854 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.36 | mm | 0.205 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
