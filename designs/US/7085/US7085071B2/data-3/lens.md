# Zoom lens, 8 elements, 5.001 to 14.6 mm, f/2.82 to 4.41

- lens: US7085071B2/data-3
- source: US7085071B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.001 to 14.6
- f_number: 2.82 to 4.41
- half_field_deg: 32.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 8 elements and 6 aspheric
surfaces. The focal length is 5.001 to 14.6 mm at f/2.82 to 4.41, with a half field of 32.6 to 11.6
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00129 | 2.8183 | 32.6 | 1.1003 | 9.19626 | 6.36534 | 3.52296 | 1.30081 |
| 2 | 8.6997 | 3.491 | 18.8 | 5.56209 | 4.72989 | 3.83244 | 6.08876 | 1.26767 |
| 3 | 14.5996 | 4.4109 | 11.6 | 8.99644 | 1.30016 | 1.00059 | 8.82056 | 1.368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.3542 | 12.5 | 1.58423 / 30.49 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.0445 | 2.8 | 1.58313 / 59.38 | element 2, asphere |
| 4 | -382.1602 | d4 | air |  |
| 5 | -27.3827 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 5.1693 | 0.7 | air | asphere |
| 7 | 7.1225 | 1.8 | 1.84666 / 23.78 | element 4 |
| 8 | 30.6902 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.138 | 2.5 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -27.5424 | 0.15 | air | asphere |
| 12 | 7.2126 | 1.9993 | 1.58913 / 61.14 | element 6 |
| 13 | -100 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 3.9513 | d14 | air |  |
| 15 | 7.7782 | 2 | 1.618 / 63.33 | element 8 |
| 16 | -381.4171 | d16 | air |  |
| 17 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.548E-04 | -2.7092E-06 | 1.5948E-08 |
| 3 | 0 | -2.9898E-04 | -9.7346E-07 | -1.6495E-09 |
| 5 | 0 | 3.7614E-06 | 6.5555E-06 | -1.9164E-07 |
| 6 | 0 | -5.1829E-04 | 1.0921E-05 | -1.6448E-06 |
| 10 | 0 | -1.4632E-04 | -7.8272E-06 | -4.4522E-07 |
| 11 | 0 | 3.0501E-04 | -5.0277E-06 | -7.2756E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00129 | mm | 0.02 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.6997 | mm | 0.0348 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 14.5996 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
