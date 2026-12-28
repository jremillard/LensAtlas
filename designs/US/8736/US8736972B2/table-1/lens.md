# Zoom lens, 10 elements, 2.96 to 6.96 mm, f/3.53 to 5.95

- lens: US8736972B2/table-1
- source: US8736972B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.96 to 6.96
- f_number: 3.53 to 5.95
- half_field_deg: 54.18 to 29.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 10 elements and 5 aspheric surfaces. The focal length is 2.96 to
6.96 mm at f/3.53 to 5.95, with a half field of 54.18 to 29.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d16 | d19 |
|---|---|---|---|---|---|---|
| 1 | 2.96 | 3.53 | 54.18 | 10.9023 | 3 | 3.82526 |
| 2 | 4.5 | 4.64 | 42.61 | 6.2 | 9.1615 | 2.36645 |
| 3 | 6.96 | 5.95 | 29.85 | 1 | 15.1319 | 1.5956 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.0668 | 0.8342 | 1.8513 / 40.1 | element 1, asphere |
| 2 | 5.636 | 3.6085 | air | asphere |
| 3 | infinity | 8.5 | 1.9037 / 31.31 |  |
| 4 | infinity | 0.9 | air |  |
| 5 | -13.5544 | 0.6 | 1.883 / 40.8 | element 2 |
| 6 | 489.4156 | 2.1878 | 1.8211 / 24.05 | element 3 |
| 7 | -12.665 | d7 | air | asphere |
| 8 | infinity | 0.2 | air | stop |
| 9 | 16.9159 | 2.3 | 1.9037 / 31.31 | element 4 |
| 10 | -98.9564 | 0.3693 | air |  |
| 11 | 5.841 | 3 | 1.497 / 81.6 | element 5 |
| 12 | -11.2426 | 1 | 1.9037 / 31.31 | element 6 |
| 13 | 6.6555 | 0.5006 | air |  |
| 14 | 97.1653 | 0.8778 | 1.6259 / 35.74 | element 7 |
| 15 | 6.5121 | 2.2423 | 1.592 / 67.02 | element 8 |
| 16 | -8.1041 | d16 | air | asphere |
| 17 | 18.2455 | 2.0607 | 1.7725 / 49.62 | element 9, asphere |
| 18 | -15.154 | 0.7174 | 1.8467 / 23.78 | element 10 |
| 19 | -21.2452 | d19 | air |  |
| 20 | infinity | 0.2 | 1.5168 / 64.19 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.19 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.77306E-04 | -2.20401E-05 | 2.30383E-07 | -7.24634E-10 |
| 2 | 0 | 4.75343E-04 | 1.75058E-05 | -1.879E-06 | 7.56548E-09 |
| 7 | 0 | -4.59561E-05 | -7.77004E-06 | 6.78126E-07 | -2.04242E-08 |
| 16 | 0 | 1.13943E-04 | -2.61009E-06 | 0 | 0 |
| 17 | 0 | -2.04178E-04 | 2.60289E-06 | -2.86408E-07 | 5.83704E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.96 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.18 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 6.96 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
