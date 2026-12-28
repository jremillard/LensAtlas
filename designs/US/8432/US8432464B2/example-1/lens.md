# Zoom lens, 13 elements, 5.14 to 48.86 mm, f/3.91 to 6.83

- lens: US8432464B2/example-1
- source: US8432464B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 48.86
- f_number: 3.91 to 6.83
- half_field_deg: 40.71 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system for image pickup apparatus".
It has 13 elements and 8 aspheric surfaces. The focal length is 5.14 to 48.86 mm at f/3.91 to 6.83,
with a half field of 40.71 to 4.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 3.91 | 40.71 | 1 | 15.07 | 7.09 | 4.12 |
| 2 | 15.64 | 5.7 | 13.07 | 9.52 | 6.54 | 3.01 | 8.1 |
| 3 | 48.86 | 6.83 | 4.225 | 15.55 | 0.5 | 2.64 | 8.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.092 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 14.641 | 2.6 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | 443.612 | 1.66 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -24.098 | 0.2 | air | asphere |
| 7 | 15.703 | 2.85 | 1.497 / 81.54 | element 3, asphere |
| 8 | -38.559 | d8 | air |  |
| 9 | -8.106 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.383 | 0.5 | air | asphere |
| 11 | 15.787 | 2.1 | 1.94595 / 17.98 | element 5 |
| 12 | -7.628 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 17.076 | d13 | air |  |
| 14 | 9.821 | 1.6 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -85.122 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 14.967 | 3.17 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.729 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -9.05 | d19 | air |  |
| 20 | 38631.547 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.131 | 2.73 | 1.51633 / 64.14 | element 11 |
| 22 | 2427.864 | 5.51 | air |  |
| 23 | 191677.874 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 15.097 | 2.47 | 2.00178 / 19.32 | element 13 |
| 25 | -15.327 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.25479E-08 | 6.41668E-08 | 4.95792E-10 |
| 6 | 0 | -5.33163E-06 | -4.27108E-08 | 7.27512E-10 |
| 7 | 0 | -1.87524E-05 | -1.73513E-07 | -1.2591E-10 |
| 9 | -0.057 | 8.81519E-04 | 2.11573E-05 | -1.27622E-06 |
| 10 | 0 | -1.49369E-04 | 3.61056E-05 | -1.63559E-06 |
| 14 | 1.844 | -4.00279E-04 | -9.91698E-06 | 1.10163E-07 |
| 15 | 3.153 | 2.65249E-05 | -6.76979E-06 | 3.90433E-07 |
| 17 | -2.246 | -1.89961E-04 | 8.77333E-08 | 2.68828E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.72 | mm | 0.00688 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.71 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.64 | mm | 0.0626 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.72 | mm | 0.00782 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.86 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.72 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 1.70427), `bf_2` (calculated 1.73187), `bf_3` (calculated
  1.79581): printed BF 1.72/1.73 is the table's fixed spacing in air; the paraxial focus of the
  printed rounded table differs by up to 0.08.
