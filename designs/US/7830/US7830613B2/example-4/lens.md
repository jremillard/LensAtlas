# Zoom lens, 10 elements, 5.07 to 34.27 mm, f/3.13 to 6.1

- lens: US7830613B2/example-4
- source: US7830613B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 34.27
- f_number: 3.13 to 6.1
- half_field_deg: 40.67 to 6.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and an imaging apparatus
incorporating the same". It has 10 elements and 6 aspheric surfaces. The focal length is 5.07 to
34.27 mm at f/3.13 to 6.1, with a half field of 40.67 to 6.27 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.13 | 40.67 | 0.25 | 10.75 | 3.95 | 2.32 |
| 2 | 12.88 | 4 | 16.305 | 6.12 | 4.11 | 2.55 | 6.98 |
| 3 | 34.27 | 6.1 | 6.27 | 11.26 | 1.7 | 15.5 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.289 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 10.848 | 3.34 | 1.788 / 47.37 | element 2 |
| 3 | 84.961 | d3 | air |  |
| 4 | 50.541 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 4.432 | 2.75 | air |  |
| 6 | -14.354 | 0.5 | 1.52542 / 55.78 | element 4, asphere |
| 7 | 22.468 | 0.1 | air | asphere |
| 8 | 9.152 | 1.3 | 1.94595 / 17.98 | element 5 |
| 9 | 21 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 5.298 | 1.47 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -44.231 | 0.1 | air | asphere |
| 13 | 4.321 | 1.6 | 1.51633 / 64.14 | element 7 |
| 14 | -15 | 0.5 | 1.90366 / 31.31 | element 8 |
| 15 | 3.5 | 1.11 | 1.68893 / 31.07 | element 9 |
| 16 | 6.162 | d16 | air | asphere |
| 17 | 10.5 | 1.69 | 1.52542 / 55.78 | element 10, asphere |
| 18 | 75.647 | d18 | air |  |
| 19 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -18.466 | 1.55007E-04 | -1.83466E-05 | 0 |
| 7 | 0 | 7.83716E-04 | -4.73526E-05 | 0 |
| 11 | -0.939 | 6.11342E-04 | 2.85705E-05 | 0 |
| 12 | 0 | -5.68675E-04 | 3.14012E-05 | 0 |
| 16 | -0.686 | 5.5714E-03 | 1.49217E-04 | 3.1123E-05 |
| 17 | 0 | 2.41648E-05 | 1.36418E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.97 | mm | 0.0159 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.67 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.88 | mm | 0.0515 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.63 | mm | 0.0345 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.27 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.15 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `bf_1` (calculated 3.92009): printed BF 3.97 equals the table spaces; paraxial
  focus of the rounded data is 3.92.
- **Doubtful value** `bf_2` (calculated 8.55834): printed BF 8.63 equals the table spaces; paraxial
  focus of the rounded data is 8.558.
- **Doubtful value** `bf_3` (calculated 5.00027): printed BF 5.15 equals the table spaces; paraxial
  focus of the rounded data is 5.0.
