# Zoom lens, 14 elements, 12.24 to 39.2 mm, f/2.88

- lens: US8988783B2/example-6
- source: US8988783B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 39.2
- f_number: 2.88
- half_field_deg: 44.23 to 15.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 14 elements and 7 aspheric surfaces. The focal length is 12.24 to 39.2 mm at
f/2.88, with a half field of 44.23 to 15.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 2.88 | 44.225 | 0.7889 | 22.7125 | 1.35 | 5.1703 |
| 2 | 21.83 | 2.88 | 26.875 | 4.3136 | 8.3799 | 5.7892 | 11.1275 |
| 3 | 39.2 | 2.88 | 15.085 | 26.976 | 1.4979 | 10.335 | 12.0939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.245 | 2.4 | 1.84666 / 23.78 | element 1 |
| 2 | 42.8118 | 7.785 | 1.7725 / 49.6 | element 2 |
| 3 | 228.7714 | d3 | air |  |
| 4 | 136.5007 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 13.5581 | 8.045 | air | asphere |
| 6 | -26.5143 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 30.9005 | 0.15 | air |  |
| 8 | 28.8989 | 3.96 | 1.84666 / 23.78 | element 5 |
| 9 | -116.0515 | 1.887 | air |  |
| 10 | -20.9956 | 1.1 | 1.72916 / 54.68 | element 6 |
| 11 | -37.9263 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 29.9636 | 3.847 | 1.7432 / 49.29 | element 7, asphere |
| 14 | -221.6927 | 3.129 | air | asphere |
| 15 | 22.3875 | 4.889 | 1.497 / 81.54 | element 8 |
| 16 | -62.696 | 0.15 | air |  |
| 17 | 68.0048 | 1.2 | 2.00069 / 25.46 | element 9 |
| 18 | 17.4694 | 1.114 | air |  |
| 19 | 16.744 | 5.603 | 1.497 / 81.54 | element 10, asphere |
| 20 | -23.8855 | d20 | air | asphere |
| 21 | -505.4659 | 2.129 | 1.84666 / 23.78 | element 11 |
| 22 | -25.5434 | 1 | 1.7432 / 49.29 | element 12 |
| 23 | 15.7082 | d23 | air | asphere |
| 24 | 42.0268 | 7.068 | 1.64 / 60.08 | element 13 |
| 25 | -23.8254 | 0.15 | air |  |
| 26 | -29.7116 | 1.5 | 1.84666 / 23.78 | element 14 |
| 27 | -57.3284 | 11.2628 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -30.3282 | 1.6412E-05 | -1.5054E-08 | 4.7817E-11 | 3.1917E-15 |
| 5 | 0.2523 | -1.5553E-05 | -7.1448E-08 | -6.9036E-11 | -4.4021E-12 |
| 13 | -0.8439 | -1.981E-05 | 1.3073E-07 | -3.9374E-10 | 0 |
| 14 | 0.0127 | -1.0891E-05 | 2.1774E-07 | -6.3195E-10 | 0 |
| 19 | -0.9724 | -3.8175E-05 | 2.2535E-07 | -4.1137E-11 | 0 |
| 20 | -0.3035 | 2.5928E-06 | 5.5275E-08 | 3.9585E-10 | 0 |
| 23 | 0.1505 | 1.6098E-06 | -8.1488E-08 | -9.6226E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.225 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 21.83 | mm | 0.0873 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.875 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 39.2 | mm | 0.157 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.085 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
