# Zoom lens, 16 elements, 9.17 to 86.4 mm, f/2.9 to 5.5

- lens: US7199940B2/example-2
- source: US7199940B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 9.17 to 86.4
- f_number: 2.9 to 5.5
- half_field_deg: 33.3 to 3.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 9.17 to 86.4 mm at f/2.9 to 5.5, with a half field of
33.3 to 3.75 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.17 | 2.9 | 33.3 | 2.8 | 30.8768 | 6.5581 | 5.9883 | 3.6766 | 1.030311 |
| 2 | 11.85 | 3.1 | 25.9 | 7.3481 | 26.2826 | 5.3364 | 8.4626 | 3.6141 | 1.029358 |
| 3 | 40 | 4.1 | 8.05 | 25.4371 | 9.4395 | 1.9683 | 16.9019 | 6.8119 | 1.016645 |
| 4 | 86.4 | 5.5 | 3.75 | 31.2435 | 2.1507 | 1.6177 | 32.8851 | 5.0128 | 0.987173 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.5209 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 49.833 | 6.55 | 1.62041 / 60.29 | element 2 |
| 3 | -2162.3403 | 0.1 | air |  |
| 4 | 37.3675 | 5.2 | 1.49782 / 82.56 | element 3 |
| 5 | 148.7011 | d5 | air |  |
| 6 | 345.7589 | 1.2 | 1.834 / 37.16 | element 4 |
| 7 | 10.6448 | 5.15 | air |  |
| 8 | -29.4991 | 0.9 | 1.7725 / 49.6 | element 5 |
| 9 | 39.4838 | 0.4 | air |  |
| 10 | 23.0042 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -34.253 | 0.9 | 1.65844 / 50.88 | element 7 |
| 12 | 180.0276 | d12 | air |  |
| 13 | 35.6811 | 1.7 | 1.7495 / 35.28 | element 8 |
| 14 | 18.411 | 2.9 | 1.49782 / 82.56 | element 9 |
| 15 | -36.7771 | 0.95 | air |  |
| 16 | infinity | 1.65 | air | stop |
| 17 | 14.5358 | 4 | 1.67003 / 47.23 | element 10 |
| 18 | -17.5011 | 3 | 1.79952 / 42.22 | element 11 |
| 19 | 17.5011 | d19 | air |  |
| 20 | 38.2155 | 3 | 1.804 / 46.57 | element 12 |
| 21 | -29.6242 | 0.1 | air |  |
| 22 | 13.6535 | 4.1 | 1.48749 / 70.23 | element 13 |
| 23 | -19.297 | 0.9 | 1.834 / 37.16 | element 14 |
| 24 | 13.2469 | d24 | air |  |
| 25 | 20.9062 | 3.8 | 1.804 / 46.57 | element 15 |
| 26 | -44.998 | 0.9 | 1.68893 / 31.07 | element 16 |
| 27 | 44.998 | d27 | air |  |
| 28 | infinity | 1.72 | 1.54437 / 70.51 |  |
| 29 | infinity | 0.956 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.85 | mm | 0.0474 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 86.4 | mm | 0.346 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
