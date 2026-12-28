# Zoom lens, 15 elements, 12.62 to 100.93 mm, f/4.04 to 6.38

- lens: US9134517B2/example-4
- source: US9134517B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 100.93
- f_number: 4.04 to 6.38
- half_field_deg: 45.7 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 15 elements and 7 aspheric surfaces. The focal length is 12.62 to 100.93 mm at f/4.04
to 6.38, with a half field of 45.7 to 6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.62 | 4.04 | 45.7 | 0.88 | 25.2 | 2.63 | 6.27 |
| 2 | 35.69 | 5.22 | 17.045 | 16.27 | 10.67 | 5.77 | 17.51 |
| 3 | 100.93 | 6.38 | 6.17 | 31.74 | 0.5 | 11.91 | 20.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.2 | 2.00069 / 25.46 | element 1 |
| 2 | 51.208 | 3.47 | 1.497 / 81.61 | element 2 |
| 3 | 93.167 | 0.29 | air |  |
| 4 | 58.951 | 3.74 | 1.72916 / 54.68 | element 3 |
| 5 | 299.583 | 0.3 | air |  |
| 6 | 42.295 | 3.41 | 1.6516 / 58.55 | element 4 |
| 7 | 116.703 | d7 | air |  |
| 8 | 1191.958 | 1 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 10.778 | 4.99 | air | asphere |
| 10 | -30 | 1 | 1.883 / 40.76 | element 6 |
| 11 | -389.403 | 0.3 | air |  |
| 12 | 75.913 | 3.29 | 1.94595 / 17.98 | element 7 |
| 13 | -33.721 | 0.69 | air |  |
| 14 | -23 | 1 | 1.88202 / 37.22 | element 8 |
| 15 | -46.754 | d15 | air | asphere |
| 16 | 12.817 | 3.16 | 1.58313 / 59.38 | element 9, asphere |
| 17 | -67.624 | 1 | air | asphere |
| 18 | infinity | 2 | air | stop |
| 19 | 19.745 | 1 | 1.90366 / 31.32 | element 10 |
| 20 | 8.219 | 3.65 | 1.48749 / 70.23 | element 11 |
| 21 | -28.313 | d21 | air |  |
| 22 | 3160.225 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 23 | 12.4 | d23 | air | asphere |
| 24 | -68.064 | 3.71 | 1.497 / 81.61 | element 13 |
| 25 | -19.501 | 0.3 | air |  |
| 26 | -63.326 | 1 | 1.90366 / 31.32 | element 14 |
| 27 | -250.27 | 2.73 | 1.497 / 81.61 | element 15 |
| 28 | -40 | 12.34 | air |  |
| 29 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.48501E-05 | -1.48446E-07 | 2.77348E-10 |
| 9 | 0.039 | 1.23777E-05 | 3.5194E-08 | -5.6221E-10 |
| 15 | 0 | -1.612E-05 | -5.64022E-08 | -5.89993E-10 |
| 16 | -1.018 | 2.66707E-05 | 1.75697E-07 | 2.04443E-10 |
| 17 | 0 | 4.71687E-05 | 0 | 0 |
| 22 | 0 | -1.33323E-04 | 0 | 0 |
| 23 | 0 | -9.95392E-05 | -6.5857E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35.69 | mm | 0.143 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.045 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 100.93 | mm | 0.404 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.17 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
