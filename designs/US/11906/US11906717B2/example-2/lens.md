# Zoom lens, 23 elements, 72.8 to 201.599 mm, f/4.66 to 5.91

- lens: US11906717B2/example-2
- source: US11906717B2
- example: Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.8 to 201.599
- f_number: 4.66 to 5.91
- half_field_deg: 16.75 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, and image capture device and interchangeable lens unit including the zoom lens system". It
has 23 elements with spherical surfaces only. The focal length is 72.8 to 201.599 mm at f/4.66 to
5.91, with a half field of 16.75 to 6.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d23 | d27 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.8 | 4.65792 | 16.7488 | 3.2085 | 26.2876 | 9.5232 | 3.0829 | 13.0064 | 23.63 | 22.626093 |
| 2 | 121.1461 | 5.48858 | 10.0452 | 28.2116 | 15.4682 | 6.4236 | 4.2635 | 18.5212 | 14.7212 | 38.742072 |
| 3 | 201.5992 | 5.90664 | 6.0901 | 55.5839 | 5.1335 | 3.4488 | 3.0829 | 31.2739 | 5.319 | 49.814047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.898 | 1.5 | 1.90366 / 31.3 | element 1 |
| 2 | 92.9279 | 0.2 | air |  |
| 3 | 99.2523 | 4.3565 | 1.59283 / 68.6 | element 2 |
| 4 | -1549.9745 | 0.15 | air |  |
| 5 | 75.9617 | 4.4869 | 1.497 / 81.6 | element 3 |
| 6 | 719.6012 | d6 | air |  |
| 7 | -118.1542 | 1.1 | 1.58913 / 61.3 | element 4 |
| 8 | 64.2088 | 1.0611 | air |  |
| 9 | infinity | 1 | 1.59349 / 67 | element 5 |
| 10 | 32.6799 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 32.6799 | 2.3706 | 1.84666 / 23.8 | element 7 |
| 12 | 67.8349 | d12 | air |  |
| 13 | 297.1008 | 2.1044 | 1.87071 / 40.7 | element 8 |
| 14 | -62.621 | 0.2 | air |  |
| 15 | 32.2544 | 3.9275 | 1.497 / 81.6 | element 9 |
| 16 | -44.0209 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -44.0209 | 1 | 2.001 / 29.1 | element 11 |
| 18 | 279.7874 | 3 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -762.0877 | 0.8 | 1.84666 / 23.8 | element 12 |
| 21 | 40.7673 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | 40.7673 | 2.8338 | 1.8061 / 33.3 | element 14 |
| 23 | -59.4697 | d23 | air |  |
| 24 | 984.4347 | 2.4755 | 1.86966 / 20 | element 15 |
| 25 | -29.9408 | 0.01 | 1.56732 / 42.8 | element 16 |
| 26 | -29.9408 | 0.6 | 1.8061 / 33.3 | element 17 |
| 27 | 29.0216 | d27 | air |  |
| 28 | 59.6857 | 5.529 | 1.65844 / 50.9 | element 18 |
| 29 | -35.9628 | 0.01 | 1.56732 / 42.8 | element 19 |
| 30 | -35.9628 | 1.2 | 1.92286 / 20.9 | element 20 |
| 31 | -51.12 | d31 | air |  |
| 32 | -66.8488 | 3.2058 | 1.85883 / 30 | element 21 |
| 33 | -32.021 | 0.01 | 1.56732 / 42.8 | element 22 |
| 34 | -32.021 | 1.3 | 1.8042 / 46.5 | element 23 |
| 35 | 125.4565 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.8 | mm | 0.291 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.62963 | mm | 0.0905 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7488 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 121.1461 | mm | 0.485 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.74736 | mm | 0.155 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 201.5992 | mm | 0.806 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.82147 | mm | 0.199 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
