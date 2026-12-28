# Zoom lens, 14 elements, 12.25 to 39.1 mm, f/2.88

- lens: US8988783B2/example-5
- source: US8988783B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 39.1
- f_number: 2.88
- half_field_deg: 44.46 to 15.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.25 to 39.1 mm at
f/2.88, with a half field of 44.46 to 15.24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.25 | 2.88 | 44.46 | 0.8433 | 19.7674 | 1.8876 | 4.6989 |
| 2 | 21.92 | 2.88 | 26.92 | 3.1723 | 6.3586 | 8.2567 | 9.7482 |
| 3 | 39.1 | 2.88 | 15.24 | 26.5044 | 1.0555 | 13.0735 | 11.7552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.0572 | 2.4 | 1.92286 / 18.9 | element 1 |
| 2 | 44.2744 | 7.101 | 1.6968 / 55.53 | element 2 |
| 3 | 207.849 | d3 | air |  |
| 4 | 159.5696 | 1.5 | 1.7432 / 49.29 | element 3, asphere |
| 5 | 12.8384 | 7.332 | air | asphere |
| 6 | -22.1355 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 22.1355 | 4.241 | 1.7552 / 27.51 | element 5 |
| 8 | -56.895 | 1.807 | air |  |
| 9 | -16.7113 | 1.1 | 1.7725 / 49.6 | element 6 |
| 10 | -29.9316 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 29.3834 | 4.596 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -148.0986 | 3.53 | air | asphere |
| 14 | 91.1635 | 4.632 | 1.497 / 81.54 | element 8 |
| 15 | -24.2108 | 0.13 | air |  |
| 16 | 42.3361 | 1.2 | 1.80518 / 25.42 | element 9 |
| 17 | 15.6885 | 8.296 | 1.497 / 81.54 | element 10 |
| 18 | -32.0641 | d18 | air | asphere |
| 19 | 573.6706 | 0.92 | 1.8061 / 40.88 | element 11, asphere |
| 20 | 12.8813 | 2.041 | 1.94595 / 17.98 | element 12 |
| 21 | 17.2342 | d21 | air |  |
| 22 | 30.0105 | 1.395 | 2.00069 / 25.46 | element 13 |
| 23 | 22.6466 | 7.173 | 1.58313 / 59.38 | element 14 |
| 24 | -36.2011 | 12.5585 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -9.0073 | 1.7086E-05 | 7.3258E-08 | -5.0052E-10 | 1.3518E-12 |
| 5 | 0.2022 | -2.0814E-05 | -1.0324E-07 | 2.0273E-09 | -2.2396E-11 |
| 12 | -2.136 | 7.7286E-07 | -5.8809E-08 | -8.1816E-10 | -3.2776E-12 |
| 13 | 8.4339 | 4.0121E-05 | -3.1751E-08 | -1.2712E-09 | -5.4995E-13 |
| 18 | -0.7208 | 5.6768E-07 | 1.3061E-08 | 1.1822E-11 | -1.162E-14 |
| 19 | 9.0337 | -1.7254E-06 | -4.0437E-08 | 3.1029E-09 | -3.4898E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.25 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.46 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 21.92 | mm | 0.0877 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.92 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 39.1 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.24 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
