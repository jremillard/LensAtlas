# Zoom lens, 16 elements, 71.5 to 294 mm, f/4.43 to 5.83

- lens: US7158315B2/table-5
- source: US7158315B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 294
- f_number: 4.43 to 5.83
- half_field_deg: 17.34 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 71.5 to 294 mm at f/4.43 to 5.83, with a half field of
17.34 to 4.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 71.5 | 4.43 | 17.345 | 1.55195 | 34.15302 | 18.78991 | 43.00002 |
| 2 | 134.9 | 4.78 | 8.91 | 36.01475 | 21.90257 | 19.40071 | 49.923243 |
| 3 | 294 | 5.83 | 4.125 | 55.38418 | 1 | 22.1107 | 69.000391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.9922 | 1.4 | 1.698947 / 30.13 | element 1 |
| 2 | 63.9533 | 8.569 | 1.496999 / 81.54 | element 2 |
| 3 | -244.971 | 0.2 | air |  |
| 4 | 126.9321 | 2.8438 | 1.693501 / 53.2 | element 3 |
| 5 | 216.9031 | d5 | air |  |
| 6 | -811.4085 | 3.2995 | 1.84666 / 23.78 | element 4 |
| 7 | -45.9839 | 1 | 1.639999 / 60.08 | element 5 |
| 8 | 53.9629 | 3.6848 | air |  |
| 9 | -41.3222 | 1 | 1.804 / 46.57 | element 6 |
| 10 | 403.6997 | d10 | air |  |
| 11 | 117.036 | 3.4927 | 1.804 / 46.57 | element 7 |
| 12 | -100.5857 | 1.5 | air |  |
| 13 | infinity | 1.048 | air | stop |
| 14 | 52.7514 | 5.2513 | 1.496999 / 81.54 | element 8 |
| 15 | -62.0004 | 1 | 1.800999 / 34.97 | element 9 |
| 16 | -445.4607 | 0.2 | air |  |
| 17 | 37.5205 | 2.9883 | 1.496999 / 81.54 | element 10 |
| 18 | 74.7018 | d18 | air |  |
| 19 | 52.6572 | 1.4 | 1.84666 / 23.78 | element 11 |
| 20 | 16.3065 | 4.5499 | 1.548141 / 45.78 | element 12 |
| 21 | 76.4617 | 12.6826 | air |  |
| 22 | -126.2398 | 3.9806 | 1.72825 / 28.46 | element 13 |
| 23 | -20.5284 | 0.2 | air |  |
| 24 | -20.6563 | 1.4 | 1.804 / 46.57 | element 14 |
| 25 | 46.6744 | 4.604 | air |  |
| 26 | 2036.2018 | 2.3561 | 1.721507 / 29.23 | element 15 |
| 27 | -113.7498 | 0.2 | air |  |
| 28 | 47.0423 | 3.6545 | 1.800999 / 34.97 | element 16 |
| 29 | 343.939 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
