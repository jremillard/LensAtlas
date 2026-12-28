# Zoom lens, 18 elements, 1 to 31.005 mm, f/1.6 to 4.71

- lens: US9746651B2/example-4
- source: US9746651B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 31.005
- f_number: 1.6 to 4.71
- half_field_deg: 28.56 to 1.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system and camera system". It has 18 elements and 6 aspheric surfaces. The focal length is 1 to
31.005 mm at f/1.6 to 4.71, with a half field of 28.56 to 1.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.60118 | 28.5605 | 0.0533 | 4.7896 | 0.1927 | 1.7408 | 0.9702 |
| 2 | 5.568 | 3.6047 | 5.8016 | 3.5641 | 0.8034 | 0.6681 | 2.2226 | 0.4885 |
| 3 | 31.005 | 4.70504 | 1.093 | 4.6153 | 0.2277 | 0.1927 | 0.1528 | 2.5582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1107 | 0.2891 | 1.80518 / 25.5 | element 1 |
| 2 | 8.0781 | 0.0019 | 1.56732 / 42.8 | element 2 |
| 3 | 8.0781 | 1.3554 | 1.437 / 95.1 | element 3 |
| 4 | -37.9835 | 0.0385 | air |  |
| 5 | 7.3706 | 0.877 | 1.497 / 81.6 | element 4 |
| 6 | 39.3163 | 0.0385 | air |  |
| 7 | 5.017 | 0.7192 | 1.59282 / 68.6 | element 5 |
| 8 | 9.7649 | d8 | air |  |
| 9 | 4.2476 | 0.1349 | 2.001 / 29.1 | element 6 |
| 10 | 1.3758 | 0.845 | air |  |
| 11 | -2.8612 | 0.1156 | 1.88202 / 37.2 | element 7, asphere |
| 12 | 3.8508 | 0.1609 | air | asphere |
| 13 | 2.7437 | 0.5743 | 1.95906 / 17.5 | element 8 |
| 14 | -5.2274 | 0.0019 | 1.56732 / 42.8 | element 9 |
| 15 | -5.2274 | 0.0964 | 2.001 / 29.1 | element 10 |
| 16 | 34.6662 | d16 | air |  |
| 17 | -34.0102 | 0.2272 | 1.9211 / 22.4 | element 11, asphere |
| 18 | -7.2946 | d18 | air |  |
| 19 | infinity | 1.7789 | air | stop |
| 20 | -39.7679 | 0.5781 | 1.4971 / 81.6 | element 12 |
| 21 | -1.8008 | 0.1356 | air | asphere |
| 22 | -1.9905 | 0.5141 | 2.001 / 29.1 | element 13 |
| 23 | -18.7254 | 0.0019 | 1.56732 / 42.8 | element 14 |
| 24 | -18.7254 | 0.7902 | 1.497 / 81.6 | element 15 |
| 25 | -2.5696 | 0.0385 | air |  |
| 26 | 5.6344 | 1.0096 | 1.5425 / 62.9 | element 16, asphere |
| 27 | -2.5979 | d27 | air | asphere |
| 28 | 22.6016 | 0.0964 | 2.001 / 29.1 | element 17 |
| 29 | 1.9688 | d29 | air |  |
| 30 | 2.9679 | 0.4349 | 1.95375 / 32.3 | element 18 |
| 31 | -9.4243 | 0.1927 | air |  |
| 32 | infinity | 0.2891 | 1.5168 / 64.2 |  |
| 33 | infinity | 0.7691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.82423E-01 | -2.00729E-01 | 7.28126E-02 |
| 12 | 0 | 1.86271E-01 | -2.11957E-01 | 8.53905E-02 |
| 17 | 0 | 2.25659E-04 | 5.10546E-05 | -1.41906E-04 |
| 21 | 0 | 4.75226E-02 | 0 | 0 |
| 26 | 0 | 8.15082E-03 | -1.36054E-03 | 2.17125E-04 |
| 27 | 0 | 1.25417E-02 | 8.97517E-04 | 1.31919E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.5605 deg, position 1 | 0.5945 | mm | 0.0119 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.568 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.8016 deg, position 2 | 0.5945 | mm | 0.0119 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 31.005 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.093 deg, position 3 | 0.5945 | mm | 0.0119 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
