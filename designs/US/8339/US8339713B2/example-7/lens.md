# Zoom lens, 16 elements, 55.89 to 294 mm, f/4.12 to 5.88

- lens: US8339713B2/example-7
- source: US8339713B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.89 to 294
- f_number: 4.12 to 5.88
- half_field_deg: 14.83 to 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 16 elements with spherical surfaces only. The focal
length is 55.89 to 294 mm at f/4.12 to 5.88, with a half field of 14.83 to 2.77 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d27 |
|---|---|---|---|---|---|---|
| 1 | 55.89 | 4.12 | 14.83 | 2.8 | 40.62 | 43.880136 |
| 2 | 130.58 | 4.52 | 6.14 | 42.17 | 24.7 | 48.940318 |
| 3 | 294 | 5.88 | 2.77 | 54.61 | 2.41 | 72.71221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.2863 | 5 | 1.5168 / 64.19 | element 1 |
| 2 | -230.6427 | 0.2 | air |  |
| 3 | 73.7181 | 2 | 1.80518 / 25.42 | element 2 |
| 4 | 51.9573 | 8.1 | 1.497 / 81.54 | element 3 |
| 5 | 725.4831 | d5 | air |  |
| 6 | -226.8215 | 1.2 | 1.741 / 52.64 | element 4 |
| 7 | 19.8012 | 3.94 | 1.84666 / 23.78 | element 5 |
| 8 | 43.4322 | 3.67 | air |  |
| 9 | -39.2946 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | -174.1508 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 56.7621 | 3.88 | 1.804 / 46.57 | element 7 |
| 13 | -92.1472 | 0.9 | air |  |
| 14 | 37.7808 | 7.33 | 1.497 / 81.54 | element 8 |
| 15 | -37.9814 | 1.41 | 1.90366 / 31.27 | element 9 |
| 16 | 37.9965 | 0.2 | air |  |
| 17 | 25.0724 | 4.7 | 1.60311 / 60.64 | element 10 |
| 18 | -155.2762 | 11.85 | air |  |
| 19 | 354.8716 | 1 | 1.7725 / 49.6 | element 11 |
| 20 | 19.4822 | 2.13 | 2.00069 / 25.46 | element 12 |
| 21 | 28.8252 | 3 | air |  |
| 22 | 67.6926 | 4.5 | 1.62004 / 36.26 | element 13 |
| 23 | -20.5128 | 2.5 | 1.741 / 52.64 | element 14 |
| 24 | -37.6961 | 2.07 | air |  |
| 25 | -22.337 | 4.33 | 1.58913 / 61.13 | element 15 |
| 26 | -11.7712 | 1 | 1.72 / 50.23 | element 16 |
| 27 | -39.6485 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.89 | mm | 0.224 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.87 | mm | 0.175 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.83 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 130.58 | mm | 0.522 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.93 | mm | 0.196 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.66 | mm | 0.291 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
