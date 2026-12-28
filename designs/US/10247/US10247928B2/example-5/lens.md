# Zoom lens, 11 elements, 3.4 to 11.03 mm, f/1.9 to 3.62

- lens: US10247928B2/example-5
- source: US10247928B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.4 to 11.03
- f_number: 1.9 to 3.62
- half_field_deg: 45.88 to 15.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus including
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 3.4 to 11.03 mm at f/1.9
to 3.62, with a half field of 45.88 to 15.37 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.9 | 45.875 | 25.43 | 2.2 | 2.2 | 2.25 |
| 2 | 7.45 | 3 | 22.58 | 13.2 | 3.47 | 14.27 | 1.15 |
| 3 | 16.33 | 4.27 | 10.41 | 2.1 | 14.15 | 15.07 | 0.76 |
| 4 | 5.03 | 2.42 | 32.685 | 19.26 | 2.28 | 8.93 | 1.62 |
| 5 | 11.03 | 3.62 | 15.37 | 7.38 | 6.65 | 17.15 | 0.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.828 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 8.493 | 2.63 | air |  |
| 3 | 15.385 | 1.2 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 9.19 | 5.72 | air | asphere |
| 5 | -14.127 | 0.5 | 1.66672 / 48.32 | element 3 |
| 6 | 43.14 | 0.59 | air |  |
| 7 | 37.628 | 3.2 | 1.94595 / 17.98 | element 4 |
| 8 | -61.446 | d8 | air |  |
| 9 | infinity | 0.4 | air | stop |
| 10 | 17.806 | 4.95 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -34.544 | 3.05 | air | asphere |
| 12 | 50.595 | 0.5 | 1.84666 / 23.78 | element 6 |
| 13 | 10.906 | 4.66 | 1.497 / 81.54 | element 7 |
| 14 | -13.576 | d14 | air |  |
| 15 | 570.648 | 0.5 | 1.497 / 81.54 | element 8 |
| 16 | 12.371 | d16 | air |  |
| 17 | 8.674 | 1.52 | 1.91082 / 35.25 | element 9 |
| 18 | 14.437 | 0.96 | air |  |
| 19 | -74.625 | 0.5 | 1.715 / 37 | element 10 |
| 20 | 7.909 | 1.22 | air |  |
| 21 | 9.461 | 4 | 1.575 / 55.8 | element 11, asphere |
| 22 | -7.949 | d22 | air | asphere |
| 23 | infinity | 1.32 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.84 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.67636E-04 | 1.45795E-05 | -1.35681E-07 | 6.56469E-10 |
| 4 | 0 | -6.60704E-04 | 1.63425E-05 | -1.12613E-07 | 0 |
| 10 | 0 | -1.81243E-05 | 1.1193E-07 | 0 | 0 |
| 11 | 0 | 1.00711E-04 | 0 | 0 | 0 |
| 21 | 0 | -4.5017E-04 | 1.54361E-05 | -3.77395E-07 | 0 |
| 22 | 0 | 5.14215E-04 | 1.2925E-05 | -4.33391E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.875 deg, position 1 | 3.084 | mm | 0.0617 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.45 | mm | 0.0298 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 16.33 | mm | 0.0653 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 5.03 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 11.03 | mm | 0.0441 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
