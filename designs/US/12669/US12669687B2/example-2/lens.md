# Zoom lens, 14 elements, 28.8 to 68.8 mm, f/2.88

- lens: US12669687B2/example-2
- source: US12669687B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.8
- f_number: 2.88
- half_field_deg: 34.92 to 17.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 14 elements and 4 aspheric surfaces. The focal length is 28.8 to 68.8 mm at f/2.88,
with a half field of 34.92 to 17.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d16 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 34.92 | 0.85 | 17.85 | 7.91 | 7.33 | 7.45 | 13 |
| 2 | 49 | 2.88 | 23.68 | 14.36 | 6.94 | 4.82 | 4.02 | 10.76 | 24.8 |
| 3 | 68.8 | 2.88 | 17.46 | 23.61 | 2 | 3.27 | 2 | 12.79 | 34.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.109 | 7.17 | 1.497 / 81.5 | element 1 |
| 2 | 4538.818 | d2 | air |  |
| 3 | 110.231 | 1.8 | 1.59522 / 67.7 | element 2 |
| 4 | 21.806 | 8.58 | air |  |
| 5 | -146.659 | 1.5 | 1.6134 / 44.3 | element 3 |
| 6 | 25.001 | 4.89 | 2.001 / 29.1 | element 4 |
| 7 | 94.515 | 4.46 | air |  |
| 8 | -42.715 | 1.3 | 1.53775 / 74.7 | element 5 |
| 9 | -130.569 | d9 | air |  |
| 10 | infinity | 1.8 | air | stop |
| 11 | 33.675 | 2.98 | 1.59522 / 67.7 | element 6 |
| 12 | 92.568 | 2.87 | air |  |
| 13 | 75.661 | 3.74 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -96.472 | 3.66 | air | asphere |
| 15 | -28.115 | 1.22 | 1.77047 / 29.7 | element 8 |
| 16 | -80.146 | d16 | air |  |
| 17 | 57.289 | 5.74 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -37.418 | 0.26 | air | asphere |
| 19 | 956.173 | 1.4 | 1.85478 / 24.8 | element 10 |
| 20 | 71.298 | 7.39 | 1.59522 / 67.7 | element 11 |
| 21 | -29.436 | d21 | air |  |
| 22 | 102.308 | 1 | 1.7847 / 26.3 | element 12 |
| 23 | 27.735 | d23 | air |  |
| 24 | -323.671 | 1.6 | 1.755 / 52.3 | element 13 |
| 25 | 27.77 | 5.39 | 1.92286 / 20.9 | element 14 |
| 26 | 135.653 | d26 | air |  |
| 27 | infinity | 2 | 1.544 / 66.3 |  |
| 28 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -4.99308E-06 | 9.56563E-11 | 2.28657E-11 | 6.19341E-13 | 0 |
| 14 | 0 | -3.09477E-06 | 9.21828E-09 | -7.68728E-11 | 9.48917E-13 | 0 |
| 17 | 0 | -5.65839E-06 | 5.09383E-08 | 9.98074E-11 | -5.71949E-13 | 2.69551E-15 |
| 18 | 0 | 2.10447E-05 | 4.37658E-08 | 9.78884E-11 | -3.21204E-13 | 2.51468E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.39 | mm | 0.0616 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.92 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.19 | mm | 0.109 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.8 | mm | 0.275 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 37.02 | mm | 0.148 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 18.9338): printed image height 21.64 is the nominal
  (distortion-corrected) sensor half diagonal; the printed half angle gives about 18.8 mm real
  chief-ray height at wide.
