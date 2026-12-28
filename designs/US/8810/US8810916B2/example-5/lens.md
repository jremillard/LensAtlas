# Zoom lens, 10 elements, 8.75 to 42.88 mm, f/4.76 to 7.49

- lens: US8810916B2/example-5
- source: US8810916B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 42.88
- f_number: 4.76 to 7.49
- half_field_deg: 35.03 to 6.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 10 elements and
3 aspheric surfaces. The focal length is 8.75 to 42.88 mm at f/4.76 to 7.49, with a half field of
35.03 to 6.87 degrees. The table gives 3 positions.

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
| 1 | 8.75 | 4.76 | 35.035 | 0.32 | 8.86 | 11.35 | 0.63 | 4.61 |
| 2 | 18.98 | 5.21 | 15.555 | 5.84 | 3.34 | 6.52 | 6.27 | 3.82 |
| 3 | 42.88 | 7.49 | 6.87 | 8.65 | 0.53 | 0.32 | 14.17 | 2.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.159 | 0.69 | 1.92286 / 20.88 | element 1 |
| 2 | 13.693 | 1.93 | 1.7432 / 49.34 | element 2 |
| 3 | -169.79 | d3 | air | asphere |
| 4 | 271.47 | 0.63 | 1.883 / 40.76 | element 3 |
| 5 | 7.53 | 1.81 | air |  |
| 6 | -11.35 | 0.63 | 1.804 / 46.57 | element 4 |
| 7 | 5.768 | 1.66 | 1.84666 / 23.78 | element 5 |
| 8 | 84.709 | d8 | air |  |
| 9 | infinity | 0.63 | air | stop |
| 10 | 17.4 | 1.17 | 1.58913 / 61.14 | element 6, asphere |
| 11 | -17.212 | d11 | air |  |
| 12 | 17.989 | 2.62 | 1.497 / 81.54 | element 7, asphere |
| 13 | -6.333 | 0.95 | 1.84666 / 23.78 | element 8 |
| 14 | -9.448 | d14 | air |  |
| 15 | -55.557 | 0.84 | 1.883 / 40.76 | element 9 |
| 16 | 10.536 | d16 | air |  |
| 17 | 26.514 | 2.25 | 1.744 / 44.78 | element 10 |
| 18 | -18.309 | 15.88 | air |  |
| 19 | infinity | 1.13 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 8.10896E-06 | 0 |
| 10 | -1.129 | -1.19491E-04 | 0 |
| 12 | 0 | -1.19231E-04 | 1.91009E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.035 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 18.98 | mm | 0.0759 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 42.88 | mm | 0.172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
