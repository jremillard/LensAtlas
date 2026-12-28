# Zoom lens, 14 elements, 8.15 to 24.68 mm, f/4.08

- lens: US11221463B2/example-7
- source: US11221463B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.15 to 24.68
- f_number: 4.08
- half_field_deg: 57.71 to 23.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 8 aspheric surfaces. The focal length is 8.15 to 24.68 mm at f/4.08,
with a half field of 57.71 to 23.91 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 8.15 | 4.08 | 57.71 | 27.94 | 13.5 | 0.5 |
| 2 | 14.18 | 4.08 | 39.11 | 11.36 | 8.11 | 14.28 |
| 3 | 24.68 | 4.08 | 23.905 | 2 | 6.07 | 38.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.399 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 19.618 | 0.15 | 1.62992 / 35 | element 2 |
| 3 | 15.962 | 2.92 | air |  |
| 4 | 16.911 | 2.5 | 1.7432 / 49.34 | element 3, asphere |
| 5 | 9.274 | 11.8 | air | asphere |
| 6 | -22.655 | 1.8 | 1.437 / 95.1 | element 4 |
| 7 | 36.531 | 4.65 | 1.90043 / 37.37 | element 5 |
| 8 | -100.51 | d8 | air |  |
| 9 | 23.184 | 2 | 1.55332 / 71.68 | element 6, asphere |
| 10 | 40.928 | d10 | air | asphere |
| 11 | infinity | 1.3 | air | stop |
| 12 | 16.91 | 5.94 | 1.497 / 81.54 | element 7, asphere |
| 13 | -45.954 | 1.95 | air | asphere |
| 14 | 23.231 | 2 | 1.437 / 95.1 | element 8 |
| 15 | -133.275 | 1 | 1.816 / 46.62 | element 9 |
| 16 | 22.755 | 0.5 | air |  |
| 17 | 31.764 | 4 | 1.497 / 81.61 | element 10 |
| 18 | -11.945 | 0.9 | 1.816 / 46.62 | element 11 |
| 19 | 14.153 | 3 | 1.54072 / 47.23 | element 12 |
| 20 | -18.427 | d20 | air |  |
| 21 | 49.7 | 4.8 | 1.4971 / 81.56 | element 13, asphere |
| 22 | -43.151 | 1 | air | asphere |
| 23 | -114.851 | 1.5 | 2.001 / 29.13 | element 14 |
| 24 | 1165.189 | 16.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.43865E-05 | -3.68079E-08 | 2.55895E-10 | -8.1617E-13 |
| 5 | -0.797 | -4.95879E-05 | -4.41855E-08 | -5.29346E-12 | 1.13819E-12 |
| 9 | 0 | 3.69569E-06 | 9.04789E-08 | 0 | 0 |
| 10 | 0 | 2.51498E-05 | 9.2358E-08 | 0 | 0 |
| 12 | 0 | 5.82681E-06 | 3.41682E-08 | -7.95438E-12 | 0 |
| 13 | 0 | 2.15542E-05 | -1.29386E-08 | -2.24696E-10 | 0 |
| 21 | 0 | 4.58794E-06 | -1.40579E-08 | 0 | 0 |
| 22 | 0 | 2.55308E-05 | -5.81351E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.71 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14.18 | mm | 0.0567 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 24.68 | mm | 0.0987 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
