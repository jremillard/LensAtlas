# Zoom lens, 13 elements, 14.55 to 58.07 mm, f/3.58 to 6.42

- lens: US9557542B2/example-6
- source: US9557542B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.55 to 58.07
- f_number: 3.58 to 6.42
- half_field_deg: 42.31 to 10.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 9 aspheric surfaces. The focal length is 14.55 to 58.07 mm at f/3.58
to 6.42, with a half field of 42.31 to 10.51 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 14.55 | 3.58 | 42.3105 | 0.5 | 17.97 | 4.64 | 6.84 |
| 2 | 20.14 | 4.16 | 29.5895 | 1.23 | 11.72 | 4.76 | 9.8 |
| 3 | 28.6 | 4.47 | 20.8105 | 5.43 | 8.27 | 4.63 | 11.62 |
| 4 | 40.23 | 5.3 | 14.96 | 6.85 | 4.55 | 4.39 | 16.32 |
| 5 | 58.07 | 6.42 | 10.5115 | 8.53 | 1.5 | 3.96 | 22.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.232 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 34.969 | 0.1 | air |  |
| 3 | 34.887 | 4.32 | 1.497 / 81.61 | element 2 |
| 4 | 158.502 | 0.1 | air |  |
| 5 | 20.371 | 4.58 | 1.72916 / 54.68 | element 3 |
| 6 | 80 | d6 | air |  |
| 7 | 102.726 | 0.9 | 1.91082 / 35.25 | element 4 |
| 8 | 10.686 | 5.01 | air |  |
| 9 | -1913.798 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 51.268 | 0.53 | air | asphere |
| 11 | -138.324 | 2.34 | 1.95906 / 17.47 | element 6 |
| 12 | -20.522 | 0.68 | air |  |
| 13 | -17.122 | 0.8 | 1.85135 / 40.1 | element 7 |
| 14 | -42.609 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 7.747 | 3.19 | 1.58313 / 59.38 | element 8, asphere |
| 17 | -84.156 | 0.1 | air | asphere |
| 18 | 20.586 | 1.75 | 1.497 / 81.61 | element 9 |
| 19 | -51.172 | 0.81 | 1.883 / 40.76 | element 10 |
| 20 | 7.424 | 0.68 | air |  |
| 21 | 9.251 | 6.19 | 1.497 / 81.61 | element 11, asphere |
| 22 | -9.712 | d22 | air | asphere |
| 23 | -18.929 | 0.8 | 1.741 / 52.64 | element 12 |
| 24 | 19.581 | 0.5 | air |  |
| 25 | 47.775 | 1.13 | 1.52542 / 55.78 | element 13, asphere |
| 26 | 75.252 | d26 | air | asphere |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.12345E-04 | 3.84824E-06 | -1.14847E-08 | -1.17069E-10 |
| 10 | 0 | -2.89644E-04 | 4.66501E-06 | -1.46745E-08 | -7.72838E-11 |
| 14 | 0 | -4.73007E-05 | -5.26587E-07 | 0 | 0 |
| 16 | -0.65 | 6.77236E-05 | 3.86735E-07 | 1.27396E-08 | 0 |
| 17 | 0 | 1.16967E-04 | -6.12108E-07 | 0 | 0 |
| 21 | 0 | -1.41517E-04 | -6.05812E-08 | 2.63013E-08 | 0 |
| 22 | 0 | 2.73725E-04 | -1.77222E-07 | 5.7379E-08 | 0 |
| 25 | 0 | 1.42863E-04 | -1.54957E-06 | 2.13922E-08 | 0 |
| 26 | 0 | -3.96541E-05 | -5E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.55 | mm | 0.0582 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3105 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20.14 | mm | 0.0806 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 28.6 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 40.23 | mm | 0.161 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 58.07 | mm | 0.232 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
