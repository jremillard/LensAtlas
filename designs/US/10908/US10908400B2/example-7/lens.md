# Zoom lens, 9 elements, 2.41 to 14.26 mm, f/1.44 to 2.54

- lens: US10908400B2/example-7
- source: US10908400B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.41 to 14.26
- f_number: 1.44 to 2.54
- half_field_deg: 37.8 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.41 to 14.26 mm at f/1.44 to 2.54, with a half field of 37.8 to 6.2 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.41 | 1.44 | 37.8 | 0.82 | 10.14 | 5.87 | 1.61 |
| 2 | 8.27 | 1.97 | 10.6 | 8.56 | 2.4 | 3.69 | 3.78 |
| 3 | 14.26 | 2.54 | 6.2 | 9.96 | 1 | 1.52 | 5.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.91 | 3.25 | 1.7725 / 49.6 | element 1 |
| 2 | -143.392 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | 108.904 | d3 | air |  |
| 4 | 108.658 | 0.4 | 2.001 / 29.1 | element 3 |
| 5 | 4.256 | 2.3 | air |  |
| 6 | -8.495 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 64.019 | 0.37 | air |  |
| 8 | 19.06 | 1.33 | 1.95906 / 17.5 | element 5 |
| 9 | -17.721 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.097 | 2.58 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -11.964 | 0.15 | air | asphere |
| 13 | 4.413 | 2.07 | 1.497 / 81.5 | element 7 |
| 14 | 39.855 | 0.35 | 2.001 / 29.1 | element 8 |
| 15 | 3.275 | 0.49 | air |  |
| 16 | 7.753 | 1.31 | 1.497 / 81.5 | element 9 |
| 17 | -9.948 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -8.54095E-04 | -7.35954E-06 | -5.82646E-07 | 2.51813E-08 | -1.76367E-09 |
| 12 | 0 | 7.8952E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.41 | mm | 0.00964 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.27 | mm | 0.0331 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.31 | mm | 0.0252 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 14.26 | mm | 0.057 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.48 | mm | 0.0339 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 8.52303): the paraxial focus of the printed tele
  prescription is at 8.52 (f=14.30 vs printed 14.26), while the spaces give the printed 8.48;
  rounding of the table at the sensitive tele end.
