# Zoom lens, 14 elements, 41.203 to 194.045 mm, f/3.79 to 6.27

- lens: US7796344B2/example-6
- source: US7796344B2
- example: Numerical Example 6, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.203 to 194.045
- f_number: 3.79 to 6.27
- half_field_deg: 16.26 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements with spherical surfaces only. The focal length is
41.203 to 194.045 mm at f/3.79 to 6.27, with a half field of 16.26 to 3.22 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.2032 | 3.78895 | 16.2596 | 2.5 | 30.8728 | 14.2711 | 27.3576 | 6.9999 | 1.029581 |
| 2 | 89.4043 | 3.83625 | 7.0951 | 40.8069 | 15.8915 | 4.6788 | 19.475 | 16.6358 | 1.025014 |
| 3 | 194.0453 | 6.26967 | 3.2212 | 49.0288 | 1.4999 | 17.4979 | 1.6 | 52.9503 | 0.899251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.7695 | 1.5 | 1.878 / 38.2 | element 1 |
| 2 | 53.7768 | 6.6646 | 1.497 / 81.6 | element 2 |
| 3 | 340.1335 | 0.1936 | air |  |
| 4 | 46.971 | 7.4098 | 1.497 / 81.6 | element 3 |
| 5 | 373.4052 | d5 | air |  |
| 6 | -52.7281 | 0.9 | 1.7567 / 36.3 | element 4 |
| 7 | 26.4086 | 2.9717 | 1.82114 / 24.1 | element 5 |
| 8 | -861.1941 | 1 | air |  |
| 9 | -421.2972 | 0.8 | 1.7567 / 36.3 | element 6 |
| 10 | 19.8258 | 2.4708 | 1.84666 / 23.8 | element 7 |
| 11 | 50.877 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 203.5946 | 1.6371 | 1.5938 / 61.4 | element 8 |
| 14 | -85.3076 | 0.1992 | air |  |
| 15 | 91.2052 | 2.6441 | 1.5254 / 70.5 | element 9 |
| 16 | -31.8136 | 0.9002 | 1.83918 / 23.9 | element 10 |
| 17 | -60.2942 | d17 | air |  |
| 18 | -99.0146 | 2.947 | 1.5254 / 70.5 | element 11 |
| 19 | -22.7051 | 1.0004 | 1.84666 / 23.8 | element 12 |
| 20 | -54.2251 | 6 | air |  |
| 21 | 138.0364 | 2.7103 | 1.80518 / 25.5 | element 13 |
| 22 | -60.8411 | d22 | air |  |
| 23 | -97.8817 | 0.7743 | 1.497 / 81.6 | element 14 |
| 24 | 31.9535 | d24 | air |  |
| 25 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2032 | mm | 0.165 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03034 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.2596 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 89.4043 | mm | 0.358 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02675 | mm | 0.0447 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.0951 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 194.0453 | mm | 0.776 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90588 | mm | 0.097 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2212 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
