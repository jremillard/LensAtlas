# Zoom lens, 16 elements, 18.5 to 131 mm, f/3.8 to 5.9

- lens: US7277235B2/example-3
- source: US7277235B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.8 to 5.9
- half_field_deg: 38.8 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.8 to 5.9, with a half field of 38.8 to
6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.8 | 38.8 | 2.46 | 16.35 | 14.93 | 41.240261 |
| 2 | 70 | 3.8 | not given | 33.89 | 6.4 | 4.79 | 64.702296 |
| 3 | 131 | 5.9 | 6.1 | 43.65 | 2.9 | 1.1 | 77.484965 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.0905 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 67.6857 | 8.0837 | 1.618 / 63.38 | element 2 |
| 3 | -613.2094 | 0.1 | air |  |
| 4 | 53.0522 | 5.5 | 1.7725 / 49.61 | element 3 |
| 5 | 131.246 | d5 | air |  |
| 6 | 107.6967 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 100.6081 | 1 | 1.804 / 46.58 | element 5 |
| 8 | 14.2885 | 5.9799 | air |  |
| 9 | -37.4985 | 0.9 | 1.7725 / 49.61 | element 6 |
| 10 | 60.0005 | 0.0044 | air |  |
| 11 | 28.8752 | 4.3 | 1.84666 / 23.78 | element 7 |
| 12 | -33.0419 | 0.3511 | air |  |
| 13 | -26.434 | 0.9 | 1.8061 / 40.94 | element 8 |
| 14 | 73.0574 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 31.8505 | 1 | 1.7859 / 44.2 | element 9 |
| 17 | 21.683 | 2.8 | 1.53172 / 48.87 | element 10 |
| 18 | -45.9949 | 1.9509 | air |  |
| 19 | -22.0786 | 0.9 | 1.804 / 46.58 | element 11 |
| 20 | -40.6412 | d20 | air |  |
| 21 | 29.5499 | 5.0004 | 1.51633 / 64.14 | element 12 |
| 22 | -95.1249 | 3.2225 | air |  |
| 23 | 54.885 | 5 | 1.497 / 81.61 | element 13 |
| 24 | -36.1062 | 0.1776 | air |  |
| 25 | -43.1181 | 2.3853 | 1.84666 / 23.78 | element 14 |
| 26 | 267.3975 | 3.8599 | air |  |
| 27 | 241.5414 | 0.2 | 1.55389 / 38.09 | element 15, asphere |
| 28 | 241.5414 | 5 | 1.58144 / 40.75 | element 16 |
| 29 | -64.6981 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 9.5637E-06 | -4.9393E-09 | -6.7442E-11 | 2.9938E-13 |
| 27 | -1 | -2.4233E-05 | -1.883E-08 | -9.2533E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.24 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.7 | mm | 0.259 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.5 | mm | 0.31 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to this height.
