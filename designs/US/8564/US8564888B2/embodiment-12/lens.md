# Zoom lens, 6 elements, 4.574 to 12.879 mm, f/3.23 to 5.12

- lens: US8564888B2/embodiment-12
- source: US8564888B2
- example: Numerical Embodiment 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.574 to 12.879
- f_number: 3.23 to 5.12
- half_field_deg: 35.36 to 12.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable power optical system and image pickup
apparatus having the same". It has 6 elements and 8 aspheric surfaces. The focal length is 4.574 to
12.879 mm at f/3.23 to 5.12, with a half field of 35.36 to 12.36 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 4.574 | 3.228 | 35.356 | 4.476 | 0.611 | 1.439 |
| 2 | 7.639 | 3.726 | 20.6165 | 2.312 | 0.65 | 3.564 |
| 3 | 12.879 | 5.123 | 12.3575 | 0.201 | 1.363 | 4.963 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.6604 | 0.6681 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 6.2554 | d2 | air | asphere |
| 3 | 2.8735 | 1.2776 | 1.77377 / 47.17 | element 2, asphere |
| 4 | -41.3684 | 0.518 | 1.79491 / 25.63 | element 3 |
| 5 | 10.6571 | 0.5 | air | asphere |
| 6 | infinity | 0.1965 | air | stop |
| 7 | 7.5874 | 0.8263 | 1.76802 / 49.24 | element 4, asphere |
| 8 | -21.6754 | d8 | air | asphere |
| 9 | 279.5342 | 0.379 | 1.82114 / 24.06 | element 5, conic |
| 10 | 3.4792 | d10 | air | asphere |
| 11 | -7.1348 | 0.936 | 1.79491 / 25.63 | element 6, conic |
| 12 | -3.7927 | 1.3721 | air | asphere |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -28.194 | -9.53942E-03 | 1.14164E-03 | -5.01129E-05 | 0 |
| 2 | -0.224 | -9.75476E-03 | 1.35826E-03 | -4.78131E-05 | 0 |
| 3 | 0.624 | -1.58057E-03 | -1.23052E-04 | 7.62687E-06 | 0 |
| 5 | 44.632 | 5.76135E-04 | 1.268E-03 | -7.09871E-05 | 0 |
| 7 | -1.283 | -2.54498E-02 | -2.93083E-03 | -1.21006E-03 | 0 |
| 8 | 44.767 | -2.16942E-02 | -2.05558E-03 | -1.25759E-05 | 0 |
| 9 | -560206.977 | 0 | 0 | 0 | 0 |
| 10 | -0.582 | 7.46329E-03 | 1.55863E-03 | -8.04564E-04 | 0 |
| 11 | -4.214 | 0 | 0 | 0 | 0 |
| 12 | -0.006 | 4.15E-03 | -2.49039E-05 | -2.17406E-05 | 2.21954E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.574 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.036 | mm | 0.00814 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.356 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 7.639 | mm | 0.0306 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.036 | mm | 0.00814 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 12.879 | mm | 0.0515 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.036 | mm | 0.00814 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
