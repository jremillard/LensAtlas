# Zoom lens, 17 elements, 4.68 to 92.7 mm, f/2.85 to 5.24

- lens: US7869136B2/example-5
- source: US7869136B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.68 to 92.7
- f_number: 2.85 to 5.24
- half_field_deg: 39.3 to 2.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 17 elements and 6 aspheric surfaces. The focal length
is 4.68 to 92.7 mm at f/2.85 to 5.24, with a half field of 39.3 to 2.16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.68 | 2.85 | 39.295 | 1 | 25.73 | 1.59 | 4.67 |
| 2 | 19.82 | 4.43 | 10.05 | 18.94 | 8.18 | 15.44 | 7.78 |
| 3 | 92.7 | 5.24 | 2.16 | 40.45 | 2.3 | 28.63 | 1.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.292 | 3.9 | 1.497 / 81.54 | element 1 |
| 2 | 2289.832 | 0.1 | air |  |
| 3 | 45.6 | 0.99 | 1.84666 / 23.78 | element 2 |
| 4 | 24.423 | 0.79 | 1.7 / 17 | element 3 |
| 5 | 27.713 | 4.57 | 1.691 / 54.82 | element 4 |
| 6 | 138.214 | d6 | air |  |
| 7 | 170.683 | 1.1 | 1.883 / 40.76 | element 5 |
| 8 | 8.53 | 4.79 | air |  |
| 9 | -46.254 | 0.8 | 1.883 / 40.76 | element 6 |
| 10 | 12.396 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 12.396 | 4.87 | 1.78472 / 25.68 | element 8 |
| 12 | -12.684 | 1.15 | air |  |
| 13 | -11.499 | 0.8 | 1.7725 / 49.6 | element 9 |
| 14 | -137.938 | d14 | air | asphere |
| 15 | infinity | 1.3 | air | stop |
| 16 | 10.743 | 4.93 | 1.58913 / 61.14 | element 10, asphere |
| 17 | -78.051 | 0.1 | air |  |
| 18 | 28.041 | 2.77 | 1.84666 / 23.78 | element 11 |
| 19 | 10.412 | 1.42 | air |  |
| 20 | 13.217 | 3.12 | 1.497 / 81.54 | element 12 |
| 21 | -36.985 | 0.64 | air |  |
| 22 | 82.67 | 1.36 | 1.53071 / 55.69 | element 13, asphere |
| 23 | 45.251 | d23 | air | asphere |
| 24 | 19.13 | 2.68 | 1.497 / 81.54 | element 14 |
| 25 | -119.09 | 0.01 | 1.514 / 42.83 | element 15 |
| 26 | -119.09 | 0.82 | 1.804 / 46.57 | element 16 |
| 27 | 76.031 | d27 | air |  |
| 28 | 147.374 | 1.63 | 1.53071 / 55.69 | element 17, asphere |
| 29 | -67.939 | 1.09 | air | asphere |
| 30 | infinity | 4 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -7.04083E-05 | -1.82904E-06 | 9.77667E-08 | -1.69705E-09 | 0 |
| 16 | 0 | -8.77784E-05 | -1.01116E-06 | 5.6418E-08 | -2.23368E-09 | 3.59187E-11 |
| 22 | 0 | -2.17277E-04 | 5.36299E-06 | -5.28517E-07 | 1.1033E-08 | -1.3725E-10 |
| 23 | 0 | -1.09771E-04 | 5.91402E-06 | -5.0913E-07 | 8.38419E-09 | -4.36735E-11 |
| 28 | 0 | 6.47128E-04 | -4.20407E-05 | -9.0415E-07 | 1.15427E-08 | 0 |
| 29 | 0 | 1.1205E-03 | -5.77871E-05 | -1.84279E-06 | 5.68107E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.68 | mm | 0.0187 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.69 | mm | 0.0188 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.295 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19.82 | mm | 0.0793 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.74 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 92.7 | mm | 0.371 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.75 | mm | 0.0464 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 4.72025): printed BF 4.74 against 4.720 calculated from the
  two-decimal zoom spaces (f also 19.808 vs 19.82); rounding of the printed table, lens file matches
  it.
