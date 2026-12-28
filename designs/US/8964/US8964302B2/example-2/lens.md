# Zoom lens, 9 elements, 3.831 to 18.394 mm, f/4.12 to 6.35

- lens: US8964302B2/example-2
- source: US8964302B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.831 to 18.394
- f_number: 4.12 to 6.35
- half_field_deg: 45.2 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having zoom lens". It
has 9 elements and 12 aspheric surfaces. The focal length is 3.831 to 18.394 mm at f/4.12 to 6.35,
with a half field of 45.2 to 11.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.831 | 4.122 | 45.2 | 0.501 | 7.743 | 8.798 | 1.369 | 1.107 |
| 2 | 9.803 | 4.893 | 20.85 | 4.366 | 3.878 | 3.478 | 3.204 | 4.592 |
| 3 | 18.394 | 6.346 | 11.4 | 7.238 | 1.007 | 0.899 | 5.264 | 5.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 299.953 | 0.45 | 2.001 / 29.13 | element 1 |
| 2 | 9.356 | 2.1 | air |  |
| 3 | infinity | 8.2 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.797 | 3.038 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -11.055 | d6 | air | asphere |
| 7 | -16.484 | 0.55 | 1.8061 / 40.88 | element 3, asphere |
| 8 | 4.847 | 1.897 | air | asphere |
| 9 | 7.817 | 1.021 | 2.10205 / 16.77 | element 4, asphere |
| 10 | 13.465 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 6.252 | 2.635 | 1.4971 / 81.56 | element 5, asphere |
| 13 | -9.244 | 3.869 | air | asphere |
| 14 | 67.469 | 0.4 | 2.001 / 29.13 | element 6 |
| 15 | 4.556 | 2.616 | 1.497 / 81.54 | element 7 |
| 16 | -10.06 | d16 | air |  |
| 17 | -7.978 | 0.5 | 1.53071 / 55.69 | element 8, asphere |
| 18 | 14.265 | d18 | air | asphere |
| 19 | 17.022 | 2.8 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -8.363 | 2.237 | air | asphere |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.193E-04 | -6.4148E-06 | 3.43E-07 | -7.1474E-09 | 0 |
| 6 | 0 | 1.8562E-04 | -5.0887E-06 | 2.8382E-07 | -5.9523E-09 | 0 |
| 7 | 0 | -1.2476E-04 | 4.1414E-05 | -2.6727E-06 | 2.6974E-08 | 0 |
| 8 | 0 | -2.5315E-03 | 1.149E-04 | 2.9216E-06 | -6.3305E-07 | 0 |
| 9 | 0 | -1.8058E-03 | 6.5818E-05 | 4.954E-06 | -5.6048E-09 | 0 |
| 10 | 0 | -1.3992E-03 | 7.2022E-05 | 8.5678E-07 | 3.4596E-07 | 0 |
| 12 | 0 | -6.2311E-04 | 1.3964E-05 | -2.7245E-06 | 1.4025E-07 | 0 |
| 13 | 0 | 7.3328E-04 | 1.0499E-05 | -2.5966E-06 | 1.5771E-07 | 0 |
| 17 | 0 | 9.7391E-03 | -1.5415E-03 | 1.3351E-04 | -3.9845E-06 | 0 |
| 18 | 0 | 1.0258E-02 | -1.5018E-03 | 1.2555E-04 | -3.5394E-06 | 0 |
| 19 | 0 | 1.2664E-03 | -7.658E-05 | 2.8783E-06 | -5.5512E-08 | 2.4683E-12 |
| 20 | 0 | 2.12E-03 | -1.1507E-04 | 3.7223E-06 | -6.4E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.831 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.7667 | mm | 0.0151 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.2 deg, position 1 | 3.26 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.803 | mm | 0.0392 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.7665 | mm | 0.0151 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.394 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.7665 | mm | 0.0151 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
