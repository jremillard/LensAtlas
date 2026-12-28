# Zoom lens, 16 elements, 41.272 to 193.415 mm, f/3.59 to 6.26

- lens: US7796344B2/example-1
- source: US7796344B2
- example: Numerical Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.272 to 193.415
- f_number: 3.59 to 6.26
- half_field_deg: 15.03 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements with spherical surfaces only. The focal length is
41.272 to 193.415 mm at f/3.59 to 6.26, with a half field of 15.03 to 3.19 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d24 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.2718 | 3.59391 | 15.0327 | 1.653 | 8.5027 | 16.9073 | 15.3069 | 2.7426 | 19.8628 | 0.990186 |
| 2 | 89.3913 | 4.6588 | 6.8445 | 22.71 | 3.4756 | 8.9078 | 10.4853 | 3.3486 | 29.5727 | 1.009283 |
| 3 | 193.4154 | 6.26304 | 3.1916 | 32.4306 | 5.9904 | 1.1313 | 1.0412 | 12.6422 | 49.9904 | 0.9951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.8886 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 55.841 | 4.3804 | 1.497 / 81.6 | element 2 |
| 3 | -538.0942 | 0.2 | air |  |
| 4 | 40.975 | 4.1744 | 1.48749 / 70.4 | element 3 |
| 5 | 171.3853 | d5 | air |  |
| 6 | 149.257 | 0.8 | 1.834 / 37.3 | element 4 |
| 7 | 19.2466 | 4.9836 | air |  |
| 8 | 31.3052 | 2.4382 | 1.84666 / 23.8 | element 5 |
| 9 | 795.709 | d9 | air |  |
| 10 | -46.1198 | 0.7994 | 1.7725 / 49.6 | element 6 |
| 11 | 37.6576 | 0.6844 | air |  |
| 12 | 22.264 | 1.3971 | 1.92286 / 20.9 | element 7 |
| 13 | 26.5994 | 8.9718 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -85.0334 | 1.8033 | 1.497 / 81.6 | element 8 |
| 16 | -35.735 | 0.1005 | air |  |
| 17 | 165.7627 | 2.0039 | 1.497 / 81.6 | element 9 |
| 18 | -69.0431 | 0.2 | air |  |
| 19 | 54.653 | 0.8 | 1.92286 / 20.9 | element 10 |
| 20 | 37.3204 | 2.7914 | 1.497 / 81.6 | element 11 |
| 21 | -93.0267 | 0.2 | air |  |
| 22 | 33.5731 | 3.545 | 1.497 / 81.6 | element 12 |
| 23 | -37.2171 | 0.8022 | 1.883 / 40.8 | element 13 |
| 24 | -94.8361 | d24 | air |  |
| 25 | 3674.437 | 0.7011 | 1.7725 / 49.6 | element 14 |
| 26 | 23.1634 | d26 | air |  |
| 27 | 54.3214 | 2.2774 | 1.7552 / 27.5 | element 15 |
| 28 | -46.5996 | 0.1 | air |  |
| 29 | 153.1881 | 0.8 | 1.83481 / 42.7 | element 16 |
| 30 | 25.4244 | d30 | air |  |
| 31 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2718 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99156 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.0327 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 89.3913 | mm | 0.358 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01132 | mm | 0.0447 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8445 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 193.4154 | mm | 0.774 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99975 | mm | 0.0967 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1916 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
