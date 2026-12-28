# Zoom lens, 16 elements, 51.25 to 243.75 mm, f/4.6 to 6.4

- lens: US11150451B2/example-9
- source: US11150451B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.25 to 243.75
- f_number: 4.6 to 6.4
- half_field_deg: 15.4 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 51.25 to 243.75 mm at f/4.6 to 6.4, with a half field of 15.4 to 3.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.25 | 4.6 | 15.4 | 2 | 38.113 | 16.656 | 8.227 | 14.321588 |
| 2 | 150 | 5.72 | 5.2 | 45.577 | 17.247 | 6.548 | 18.336 | 34.527556 |
| 3 | 243.75 | 6.4 | 3.2 | 56.263 | 1.633 | 2.584 | 22.3 | 50.041592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1416.7912 | 2.989 | 1.58913 / 61.2 | element 1 |
| 2 | -147.91784 | 0 | air |  |
| 3 | 61.00249 | 2 | 1.6727 / 32.2 | element 2 |
| 4 | 38.2226 | 4.859 | 1.5168 / 63.9 | element 3 |
| 5 | 119.1429 | d5 | air |  |
| 6 | 102.36977 | 2.902 | 1.84666 / 23.8 | element 4 |
| 7 | -68.94932 | 0 | air |  |
| 8 | -390.03851 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 50.57712 | 2.261 | air |  |
| 10 | -32.76989 | 1 | 1.83481 / 42.7 | element 6 |
| 11 | 327.50948 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 63.22768 | 4.29 | 1.618 / 63.3 | element 7 |
| 14 | -25.88397 | 1 | 1.85026 / 32.4 | element 8 |
| 15 | -67.95813 | 0 | air |  |
| 16 | 23.41092 | 2.701 | 1.83481 / 42.7 | element 9 |
| 17 | 39.30737 | 9.905 | air |  |
| 18 | 5597.303 | 1 | 1.83481 / 42.7 | element 10 |
| 19 | 16.1284 | 3.916 | 1.49782 / 82.6 | element 11 |
| 20 | -55.01811 | 0 | air |  |
| 21 | 93.69151 | 2.031 | 1.85026 / 32.4 | element 12 |
| 22 | -181.95197 | d22 | air |  |
| 23 | -55.96543 | 2.264 | 1.71736 / 29.6 | element 13 |
| 24 | -23.93891 | 1.325 | air |  |
| 25 | -26.15067 | 1 | 1.83481 / 42.7 | element 14 |
| 26 | 157.23705 | d26 | air |  |
| 27 | -17.83804 | 1 | 1.49782 / 82.6 | element 15 |
| 28 | -36.29943 | 0 | air |  |
| 29 | -389.26337 | 2.56 | 1.85 / 27 | element 16 |
| 30 | -56.49544 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.25 | mm | 0.205 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.319 | mm | 0.0573 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.4 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.524 | mm | 0.138 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.2 deg, position 2 | 14 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 243.75 | mm | 0.975 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.036 | mm | 0.2 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2 deg, position 3 | 14 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
