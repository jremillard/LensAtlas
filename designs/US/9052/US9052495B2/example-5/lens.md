# Zoom lens, 15 elements, 10.3 to 21.34 mm, f/3.5 to 4.6

- lens: US9052495B2/example-5
- source: US9052495B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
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
| 1 | 10.3 | 3.5 | 52.98 | 21.65 | 1 | 10.5 | 35 |
| 2 | 15.15 | 4.6 | 42.03 | 9.33 | 5.5 | 6.22 | 41.57 |
| 3 | 21.34 | 4.6 | 32.62 | 2 | 9.08 | 1.64 | 51.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -389.156 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 17.048 | 3.32 | air |  |
| 3 | 34.838 | 2 | 1.6404 / 18.9 | element 2, asphere |
| 4 | 26.062 | 12.14 | air | asphere |
| 5 | -56.579 | 1.31 | 1.65844 / 50.9 | element 3 |
| 6 | 25.399 | 0.27 | air |  |
| 7 | 26.084 | 3.72 | 1.84666 / 23.8 | element 4 |
| 8 | 94.316 | d8 | air |  |
| 9 | 51.845 | 1.41 | 1.91082 / 35.3 | element 5 |
| 10 | 10.841 | 3.28 | 1.61293 / 37 | element 6 |
| 11 | 1648.332 | 2 | air |  |
| 12 | infinity | 1.24 | air | stop |
| 13 | 23.683 | 2.96 | 1.51742 / 52.4 | element 7 |
| 14 | -22.69 | d14 | air |  |
| 15 | -60.281 | 0.8 | 1.883 / 40.8 | element 8 |
| 16 | 27.442 | 0.15 | air |  |
| 17 | 24.399 | 2.13 | 1.84666 / 23.8 | element 9 |
| 18 | 139.226 | d18 | air |  |
| 19 | 30.528 | 4.43 | 1.48749 / 70.2 | element 10 |
| 20 | -20.435 | 1 | 1.80518 / 25.4 | element 11 |
| 21 | 25.377 | 0.2 | air |  |
| 22 | 30.342 | 2.46 | 1.6355 / 23.9 | element 12, asphere |
| 23 | -53.965 | 0.28 | air | asphere |
| 24 | -52.094 | 2.65 | 1.48749 / 70.2 | element 13 |
| 25 | -28.914 | 0.15 | air |  |
| 26 | 197.311 | 1 | 1.49866 / 43.1 | element 14 |
| 27 | 17.673 | 0.05 | air |  |
| 28 | 17.673 | 7.51 | 1.48749 / 70.2 | element 15 |
| 29 | -32.74 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.86394E-05 | -5.69472E-08 | 8.46323E-11 | -6.91093E-14 | 2.64754E-17 |
| 3 | 0 | 9.01824E-05 | -6.68018E-08 | -1.49075E-11 | -5.39157E-13 | -1.02385E-15 |
| 4 | 0 | 1.0133E-04 | 2.25259E-07 | -1.29504E-09 | -1.14361E-12 | 3.26356E-15 |
| 22 | 0 | 1.79686E-05 | 3.43912E-07 | 1.04995E-09 | -4.90873E-11 | -4.35795E-14 |
| 23 | 0 | 3.15368E-06 | 1.31291E-07 | 1.54175E-09 | 3.97578E-11 | -9.15449E-13 |
| 29 | 0 | 2.88258E-05 | -5.85339E-08 | 2.72191E-09 | -2.3126E-11 | 9.54498E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.57 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.34 | mm | 0.0854 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.36 | mm | 0.205 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
