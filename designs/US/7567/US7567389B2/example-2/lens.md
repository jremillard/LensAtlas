# Zoom lens, 8 elements, 3.753 to 18.012 mm, f/3.5 to 5.62

- lens: US7567389B2/example-2
- source: US7567389B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.753 to 18.012
- f_number: 3.5 to 5.62
- half_field_deg: 38.61 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 8 elements and 6 aspheric surfaces. The focal length is 3.753 to 18.012
mm at f/3.5 to 5.62, with a half field of 38.61 to 8.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.753 | 3.5 | 38.606 | 6.5185 | 0.4537 | 7.1185 | 1.3006 | 6.4587 | 0.498738 |
| 2 | 8.256 | 4.1 | 18.484 | 3.1557 | 3.8165 | 3.7557 | 6.4932 | 4.6289 | 0.497337 |
| 3 | 18.012 | 5.625 | 8.79 | 0.4 | 6.5722 | 1 | 12.8495 | 1.0283 | 0.492502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.94 | 0.7 | 1.8047 / 40.95 | element 1 |
| 2 | 6.209 | 3.35 | air | asphere |
| 3 | infinity | 7.8 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | 10.302 | 0.4 | 1.8061 / 33.27 | element 2 |
| 6 | 4.723 | 2.6 | 1.76802 / 49.23 | element 3 |
| 7 | -16.036 | d7 | air | asphere |
| 8 | -12.336 | 1.3 | 1.92286 / 20.88 | element 4 |
| 9 | -4.347 | 0.4 | 1.83481 / 42.72 | element 5 |
| 10 | 9.704 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 3.807 | 1.8 | 1.58913 / 61.24 | element 6, asphere |
| 13 | -8.071 | 0.1 | air | asphere |
| 14 | 51.538 | 1.5 | 1.84666 / 23.78 | element 7 |
| 15 | 3.82 | d15 | air |  |
| 16 | 21.215 | 1.7 | 1.53048 / 55.72 | element 8, asphere |
| 17 | -10.754 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.1719E-04 | -2.6099E-05 | 8.0678E-07 | -2.0214E-08 |
| 7 | 0 | 1.83E-04 | -7.4218E-07 | 2.3925E-07 | -1.4574E-08 |
| 12 | 0 | -1.7614E-03 | 4.0759E-04 | -1.1872E-04 | 1.7455E-05 |
| 13 | 0 | 2.3644E-03 | 6.7233E-04 | -1.9906E-04 | 3.1381E-05 |
| 16 | 0 | -1.1632E-03 | 2.2322E-04 | -2.3575E-05 | 1.0245E-06 |
| 17 | 0 | -1.4103E-03 | 2.8719E-04 | -2.4904E-05 | 9.9023E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.753 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5001 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.606 deg, position 1 | 2.848 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.256 | mm | 0.033 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.484 deg, position 2 | 2.848 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.012 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.79 deg, position 3 | 2.848 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
