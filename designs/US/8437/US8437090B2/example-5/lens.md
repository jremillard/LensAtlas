# Zoom lens, 12 elements, 5.01 to 68.25 mm, f/3.08 to 6.08

- lens: US8437090B2/example-5
- source: US8437090B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 68.25
- f_number: 3.08 to 6.08
- half_field_deg: 38.19 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.01 to 68.25
mm at f/3.08 to 6.08, with a half field of 38.19 to 3.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 3.08 | 38.19 | 0.69 | 14.63 | 1.9 | 1.6 | 6.7 |
| 2 | 16.66 | 4.34 | 13.13 | 11.39 | 3.75 | 2.45 | 3.07 | 13.85 |
| 3 | 68.25 | 6.08 | 3.22 | 26.74 | 0.69 | 3.59 | 21.07 | 7.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.956 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.657 | 2.4 | 1.497 / 81.5 | element 2 |
| 3 | 383.163 | 0.2 | air |  |
| 4 | 28.893 | 1.95 | 1.6968 / 55.5 | element 3 |
| 5 | 126.728 | d5 | air |  |
| 6 | -112.475 | 0.95 | 1.85135 / 40.1 | element 4 |
| 7 | 5.364 | 2.13 | air | asphere |
| 8 | -34.451 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 19.993 | 0.2 | air |  |
| 10 | 10.523 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 59.521 | d11 | air |  |
| 12 | 7.637 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -48.324 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 13.71 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.544 | 0.48 | air |  |
| 17 | 60.712 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -9.339 | d18 | air |  |
| 19 | -15.865 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 45.081 | d20 | air |  |
| 21 | 17.556 | 2.2 | 1.6968 / 55.5 | element 11 |
| 22 | -32.092 | 0.6 | 1.92286 / 18.9 | element 12 |
| 23 | -67.453 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.08028 | 7.05087E-04 | 2.09739E-05 | -7.34249E-07 | 2.84558E-08 |
| 12 | -1.42301 | 8.27856E-05 | 1.64853E-05 | 2.43605E-06 | -2.21873E-07 |
| 13 | -165.69 | 1.77865E-05 | 2.70905E-05 | 1.92902E-06 | -2.07273E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.63 | mm | 0.0305 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.19 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16.66 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.77 | mm | 0.0591 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.13 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.37 | mm | 0.0341 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 8.41068): printed tele BF 8.37 differs by 0.04 from the
  paraxial focus of the rounded table.
