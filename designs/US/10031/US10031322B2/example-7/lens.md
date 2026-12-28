# Zoom lens, 10 elements, 5.8 to 14.5 mm, f/2.69 to 4.54

- lens: US10031322B2/example-7
- source: US10031322B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 14.5
- f_number: 2.69 to 4.54
- half_field_deg: 30.4 to 12.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 10
elements and 3 aspheric surfaces. The focal length is 5.8 to 14.5 mm at f/2.69 to 4.54, with a half
field of 30.4 to 12.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.688 | 30.4 | 14.10553 | 1.54225 | 2.3279 |
| 2 | 9.17005 | 3.4974 | 20.05 | 7.78994 | 5.16705 | 5.01801 |
| 3 | 14.49992 | 4.5402 | 12.7 | 2.48873 | 2.56297 | 12.92472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.076 | 1.4 | 1.7432 / 49.34 | element 1 |
| 2 | 7.9352 | 2.8 | air | asphere |
| 3 | infinity | 6.5 | 1.56883 / 56.36 |  |
| 4 | infinity | 6 | 1.56883 / 56.36 |  |
| 5 | infinity | 0.8 | air |  |
| 6 | -18.861 | 0.8 | 1.72916 / 54.68 | element 2 |
| 7 | 29.746 | 0.5273 | air |  |
| 8 | 25.185 | 1.9 | 1.84666 / 23.78 | element 3 |
| 9 | -121.8149 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 11.8772 | 1.9992 | 1.497 / 81.54 | element 4, asphere |
| 12 | -22.2117 | 0.3 | air |  |
| 13 | 8.0295 | 1.9997 | 1.48749 / 70.23 | element 5 |
| 14 | -16.2855 | 0.7997 | 1.64769 / 33.79 | element 6 |
| 15 | -52.6732 | 0.3 | air |  |
| 16 | 7.3242 | 1.3308 | 1.84666 / 23.78 | element 7 |
| 17 | 4.4772 | 1.2 | air |  |
| 18 | 17.2769 | 1.1317 | 1.8061 / 40.92 | element 8 |
| 19 | 6.2199 | d19 | air |  |
| 20 | 9.0812 | 2 | 1.618 / 63.33 | element 9 |
| 21 | 19.8406 | d21 | air |  |
| 22 | -34.2139 | 2 | 1.58313 / 59.38 | element 10, asphere |
| 23 | -9.7728 | 1.0032 | air |  |
| 24 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.8 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 1.0003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -9.3483E-05 | 1.4787E-07 | -4.562E-08 |
| 11 | 0 | -2.6863E-04 | -1.0879E-07 | 3.8711E-09 |
| 22 | 0 | -4.8081E-04 | 5.9535E-06 | -1.6767E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.17005 | mm | 0.0367 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 14.49992 | mm | 0.058 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
