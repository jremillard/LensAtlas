# Zoom lens, 9 elements, 15.37 to 43.1 mm, f/3.6 to 6.44

- lens: US12504608B2/example-2
- source: US12504608B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.37 to 43.1
- f_number: 3.6 to 6.44
- half_field_deg: 35.41 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
same, and imaging system". It has 9 elements and 3 aspheric surfaces. The focal length is 15.37 to
43.1 mm at f/3.6 to 6.44, with a half field of 35.41 to 17.59 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.37 | 3.6 | 35.41 | 28.75 | 5.04 | 2.16 | 3.13 | 1.2 |
| 2 | 29.58 | 5.1 | 24.79 | 9.05 | 4.05 | 3.14 | 2.98 | 12.9 |
| 3 | 43.1 | 6.44 | 17.59 | 2.85 | 4.2 | 2.99 | 3.08 | 24.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -341.387 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 16.611 | 7.01 | air |  |
| 3 | 20.001 | 2.36 | 1.86966 / 20 | element 2 |
| 4 | 25.742 | d4 | air |  |
| 5 | 91.61 | 2.86 | 1.48749 / 70.2 | element 3 |
| 6 | -37.884 | 0.8 | air |  |
| 7 | 12.397 | 3.07 | 1.497 / 81.5 | element 4 |
| 8 | -29.591 | 0.8 | 1.84666 / 23.9 | element 5 |
| 9 | -101.644 | 2.19 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -9.274 | 2.67 | 1.52996 / 55.8 | element 6 |
| 12 | -7.981 | d12 | air | asphere |
| 13 | -20.001 | 0.5 | 1.53172 / 48.8 | element 7 |
| 14 | 73.408 | d14 | air |  |
| 15 | -49.333 | 1.8 | 1.52996 / 55.8 | element 8, asphere |
| 16 | -722.713 | d16 | air | asphere |
| 17 | -65.372 | 3.34 | 1.63854 / 55.4 | element 9 |
| 18 | -27.178 | 8.97 | air |  |
| 19 | infinity | 1.24 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 1.82762E-04 | 1.07093E-06 | 2.26228E-08 | 0 | 0 |
| 15 | 0 | -8.40887E-04 | 5.52694E-06 | -2.71953E-07 | 0 | 0 |
| 16 | 0 | -6.8045E-04 | 6.8448E-06 | -1.5878E-07 | 8.96963E-10 | 3.78436E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.37 | mm | 0.0615 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.18 | mm | 0.0407 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 29.58 | mm | 0.118 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.18 | mm | 0.0407 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.1 | mm | 0.172 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.18 | mm | 0.0407 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
