# Zoom lens, 9 elements, 5.522 to 15.981 mm, f/2.48 to 4.5

- lens: US10031322B2/example-9
- source: US10031322B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.522 to 15.981
- f_number: 2.48 to 4.5
- half_field_deg: 32.25 to 11.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 9
elements and 3 aspheric surfaces. The focal length is 5.522 to 15.981 mm at f/2.48 to 4.5, with a
half field of 32.25 to 11.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d12 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.52179 | 2.477 | 32.25 | 17.73448 | 1.2 | 2.603 |
| 2 | 7.96811 | 2.9873 | 22.35 | 10.81643 | 3.8 | 5.58623 |
| 3 | 15.98093 | 4.5 | 11.35 | 2 | 3.5 | 15.86209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.2658 | 1 | 1.741 / 52.64 | element 1 |
| 2 | 8.6245 | 3.3711 | air |  |
| 3 | infinity | 5.84 | 1.804 / 46.57 |  |
| 4 | infinity | 5.4952 | 1.804 / 46.57 |  |
| 5 | infinity | 0.3221 | air |  |
| 6 | 300 | 1 | 1.7432 / 49.34 | element 2 |
| 7 | 15.3314 | 0.5979 | air | asphere |
| 8 | 15.8974 | 1.4903 | 1.84666 / 23.78 | element 3 |
| 9 | 43.0822 | d9 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 63.9771 | 1.3913 | 1.618 / 63.33 | element 4 |
| 12 | -23.238 | d12 | air |  |
| 13 | 7.9674 | 2.3478 | 1.48749 / 70.23 | element 5, asphere |
| 14 | -68.3182 | 0.1 | air |  |
| 15 | 24.3652 | 3.3012 | 1.84666 / 23.78 | element 6 |
| 16 | 7.788 | 0.2484 | air |  |
| 17 | 9.2912 | 2.1349 | 1.72916 / 54.68 | element 7 |
| 18 | -19.4929 | 0.7 | 1.53172 / 48.84 | element 8 |
| 19 | 5.2999 | d19 | air |  |
| 20 | -22.5496 | 2.5068 | 1.58913 / 61.14 | element 9, asphere |
| 21 | -6.5395 | 1 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 24 | infinity | 0.8 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.0894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -6.9423E-05 | 1.9216E-07 | -2.3395E-08 |
| 13 | 0 | -2.1881E-04 | -2.0288E-06 | 7.6472E-10 |
| 20 | 0 | -1.0095E-03 | 3.4022E-05 | -1.7165E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.52179 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 7.96811 | mm | 0.0319 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 15.98093 | mm | 0.0639 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
