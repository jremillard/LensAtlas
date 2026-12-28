# Zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.54 to 5.29

- lens: US8736972B2/example-4
- source: US8736972B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.96 to 6.96
- f_number: 3.54 to 5.29
- half_field_deg: 55.41 to 29.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 2.96 to
6.96 mm at f/3.54 to 5.29, with a half field of 55.41 to 29.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 2.96 | 3.54 | 55.41 | 13.22754 | 3.51517 | 3.88606 |
| 2 | 4.1 | 4.3 | 45.66 | 9.20338 | 8.42539 | 3 |
| 3 | 6.96 | 5.29 | 29.34 | 1.24966 | 9.43976 | 9.93936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.3318 | 0.8 | 1.851348 / 40.1 | element 1, asphere |
| 2 | 6.776 | 2.8 | air | asphere |
| 3 | 15.7352 | 0.6 | 1.883 / 40.8 | element 2 |
| 4 | 9.3516 | 1.54 | air |  |
| 5 | infinity | 7.5 | 1.804 / 46.57 |  |
| 6 | infinity | 1 | air |  |
| 7 | -11.7332 | 1.85 | 1.883 / 40.8 | element 3 |
| 8 | 38.2677 | 2.2 | 1.821145 / 24.05 | element 4 |
| 9 | -14.726 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 6.0463 | 2 | 1.58313 / 59.46 | element 5, asphere |
| 12 | -21.82 | 0.8 | air |  |
| 13 | 11.512 | 2 | 1.496997 / 81.6 | element 6 |
| 14 | -5.8738 | 0.55 | 1.834001 / 37.34 | element 7 |
| 15 | 5.9946 | 0.73 | air |  |
| 16 | 15.2923 | 0.94 | 1.693504 / 53.34 | element 8 |
| 17 | -33.0389 | d17 | air |  |
| 18 | 17.8239 | 2.36 | 1.496997 / 81.6 | element 9 |
| 19 | -9.7954 | 0.52 | 1.69895 / 30.05 | element 10 |
| 20 | -21.6183 | d20 | air |  |
| 21 | 14.3485 | 1.28 | 1.5311 / 55.91 | element 11, asphere |
| 22 | -85.1654 | 0.5 | air |  |
| 23 | infinity | 0.2 | 1.5168 / 64.19 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.19 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.9198E-04 | -1.96234E-05 | 1.86478E-07 | -6.98907E-10 |
| 2 | 0 | 9.36261E-04 | 1.883E-05 | -9.38647E-07 | 8.65219E-09 |
| 9 | 0 | -6.00443E-05 | 1.9704E-06 | 0 | 0 |
| 11 | 0 | -2.77742E-04 | -1.89349E-06 | 0 | 0 |
| 21 | 0 | -1.67697E-03 | 9.66606E-05 | -5.75704E-06 | 1.20602E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.96 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.41 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 4.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 6.96 | mm | 0.0278 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
