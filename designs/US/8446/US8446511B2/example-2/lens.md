# Zoom lens, 12 elements, 14.279 to 40.649 mm, f/3.52 to 5.76

- lens: US8446511B2/example-2
- source: US8446511B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.279 to 40.649
- f_number: 3.52 to 5.76
- half_field_deg: 42.05 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length
is 14.279 to 40.649 mm at f/3.52 to 5.76, with a half field of 42.05 to 14.55 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.27926 | 3.521 | 42.05 | 1.05836 | 26.03096 | 9.89578 | 1.41294 | 13.18859 |
| 2 | 24.22818 | 3.6928 | 23.9 | 12.42282 | 4.86906 | 13.84712 | 1.11656 | 19.38467 |
| 3 | 40.64942 | 5.7579 | 14.55 | 16.86721 | 3.51074 | 1.52108 | 2.23423 | 27.4414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.3405 | 1.5 | 1.94595 / 17.98 | element 1 |
| 2 | 70.7392 | 4.5 | 1.6968 / 55.53 | element 2 |
| 3 | -941.2812 | d3 | air |  |
| 4 | 2092.0128 | 1.2 | 1.83481 / 42.71 | element 3 |
| 5 | 15.9497 | 6.3742 | air |  |
| 6 | -304.5423 | 1.1 | 1.6935 / 53.2 | element 4, asphere |
| 7 | 37.4086 | 0.8222 | air |  |
| 8 | 26.1684 | 3.5 | 1.84666 / 23.78 | element 5 |
| 9 | 151.1493 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 21.4719 | 3 | 1.76802 / 49.24 | element 6, asphere |
| 12 | -86.603 | 1 | 1.84666 / 23.78 | element 7 |
| 13 | 126.7776 | 5.8273 | air |  |
| 14 | 17.9813 | 5 | 1.497 / 81.54 | element 8, asphere |
| 15 | -19.2416 | 0.2 | air | asphere |
| 16 | -156.68 | 1 | 1.8 / 29.84 | element 9 |
| 17 | 16.7907 | 2.3 | air |  |
| 18 | 31.1241 | 2 | 1.8061 / 40.92 | element 10 |
| 19 | 910.8764 | d19 | air |  |
| 20 | 63.7665 | 1 | 1.8061 / 40.92 | element 11 |
| 21 | 16.1697 | 1 | 1.67412 / 20.1 | element 12 |
| 22 | 25.673 | d22 | air | asphere |
| 23 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.9845 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.5976E-07 | -1.7971E-08 | 8.0384E-11 | 0 |
| 11 | 0 | -5.9689E-06 | -4.7338E-08 | -1.5467E-10 | 1.1302E-12 |
| 14 | 0 | -4.8253E-05 | -5.603E-08 | -4.4899E-10 | 0 |
| 15 | 0 | 8.5204E-05 | -3.5979E-07 | 8.8359E-10 | 0 |
| 22 | 0 | -2.1364E-06 | 1.0987E-07 | 4.0071E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27926 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.05 deg, position 1 | 10.8 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.22818 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.64942 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
