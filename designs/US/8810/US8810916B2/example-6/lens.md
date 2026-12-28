# Zoom lens, 10 elements, 8.75 to 70.01 mm, f/4.61 to 6.89

- lens: US8810916B2/example-6
- source: US8810916B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 70.01
- f_number: 4.61 to 6.89
- half_field_deg: 35.34 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 10 elements and
3 aspheric surfaces. The focal length is 8.75 to 70.01 mm at f/4.61 to 6.89, with a half field of
35.34 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 4.61 | 35.345 | 0.32 | 8.22 | 5.61 | 1.74 | 2.17 |
| 2 | 23.47 | 5.77 | 12.8 | 8 | 3.12 | 3.75 | 9.05 | 2.57 |
| 3 | 70.01 | 6.89 | 4.3 | 16.69 | 0.53 | 0.32 | 12.22 | 3.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.922 | 0.69 | 1.92286 / 20.88 | element 1 |
| 2 | 13.641 | 1.85 | 1.7432 / 49.34 | element 2 |
| 3 | 675.228 | d3 | air | asphere |
| 4 | 59.183 | 0.63 | 1.883 / 40.76 | element 3 |
| 5 | 7.791 | 1.67 | air |  |
| 6 | -13.284 | 0.63 | 1.788 / 47.37 | element 4 |
| 7 | 5.291 | 1.56 | 1.84666 / 23.78 | element 5 |
| 8 | 20.508 | d8 | air |  |
| 9 | infinity | 0.63 | air | stop |
| 10 | 10.563 | 1.14 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -88.837 | d11 | air |  |
| 12 | 22.912 | 2.79 | 1.497 / 81.54 | element 7, asphere |
| 13 | -5.799 | 0.63 | 1.883 / 40.76 | element 8 |
| 14 | -8.08 | d14 | air |  |
| 15 | 76.938 | 0.63 | 1.92286 / 20.88 | element 9 |
| 16 | 10.966 | d16 | air |  |
| 17 | 21.041 | 1.56 | 1.75211 / 25.05 | element 10 |
| 18 | -53.913 | 15.64 | air |  |
| 19 | infinity | 1.13 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 5.18448E-06 | 0 |
| 10 | -0.519 | -1.61816E-04 | 0 |
| 12 | 0 | -3.08602E-04 | 1.32629E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.345 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 23.47 | mm | 0.0939 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 70.01 | mm | 0.28 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
