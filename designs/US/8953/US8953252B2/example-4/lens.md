# Zoom lens, 8 elements, 4.65 to 20.49 mm, f/3.72 to 6.87

- lens: US8953252B2/example-4
- source: US8953252B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.65 to 20.49
- f_number: 3.72 to 6.87
- half_field_deg: 37.68 to 10.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.65 to 20.49 mm at f/3.72 to
6.87, with a half field of 37.68 to 10.04 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.72 | 37.68 | 0.3 | 10.03 | 3.64 | 4.53 |
| 2 | 12.37 | 5.83 | 16.46 | 4.63 | 3.63 | 11.87 | 3.21 |
| 3 | 34.61 | 6.89 | 5.94 | 15.1 | 0.1 | 15.52 | 3 |
| 4 | 7.9 | 4.9 | 25.765 | 1.03 | 5.64 | 8.47 | 3.65 |
| 5 | 20.49 | 6.87 | 10.04 | 9.1 | 1.87 | 15.43 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.433 | 0.7 | 1.63493 / 23.9 | element 1 |
| 2 | 12.212 | 0.1 | air |  |
| 3 | 12.511 | 2.6 | 1.53071 / 55.69 | element 2 |
| 4 | -85.562 | d4 | air | asphere |
| 5 | -2720.642 | 0.29 | 1.72916 / 54.68 | element 3 |
| 6 | 5.03 | 2.32 | air |  |
| 7 | -25.429 | 1.67 | 1.63493 / 23.9 | element 4, asphere |
| 8 | -7.702 | 0.4 | air | asphere |
| 9 | -7.025 | 0.6 | 1.53071 / 55.69 | element 5 |
| 10 | -114.323 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.39 | 1.21 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -18.447 | 0.1 | air |  |
| 14 | 5.929 | 0.7 | 1.63493 / 23.9 | element 7 |
| 15 | 2.685 | d15 | air | asphere |
| 16 | -30.855 | 1.25 | 1.53071 / 55.69 | element 8 |
| 17 | -9.547 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 9.03643E-06 | 0 |
| 7 | 0 | -3.35623E-04 | 0 |
| 8 | 0 | -1.99627E-04 | 0 |
| 10 | 0 | -6.62016E-04 | 0 |
| 12 | 0 | -2.2096E-03 | -2.48285E-04 |
| 15 | 0 | 1.86945E-03 | 0 |
| 17 | 0 | 8.25458E-04 | -1.54961E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.37 | mm | 0.0495 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.61 | mm | 0.138 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 7.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 20.49 | mm | 0.082 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
