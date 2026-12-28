# Zoom lens, 13 elements, 41.211 to 193.733 mm, f/3.73 to 7.18

- lens: US7796344B2/example-4
- source: US7796344B2
- example: Numerical Example 4, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.211 to 193.733
- f_number: 3.73 to 7.18
- half_field_deg: 16.24 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements with spherical surfaces only. The focal length is
41.211 to 193.733 mm at f/3.73 to 7.18, with a half field of 16.24 to 3.23 degrees. The table gives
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41.211 | 3.73123 | 16.2431 | 4 | 29.1704 | 9.5265 | 26.3617 | 3 |
| 2 | 89.3336 | 4.26565 | 7.0701 | 37.0408 | 12.4 | 9.5266 | 17.1321 | 12.5469 |
| 3 | 193.7326 | 7.17771 | 3.2335 | 46.5472 | 1.4999 | 9.5269 | 1.6 | 56.8386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.5908 | 1.5 | 1.878 / 38.2 | element 1 |
| 2 | 46.5943 | 5.4597 | 1.497 / 81.6 | element 2 |
| 3 | 155.0195 | 0.1936 | air |  |
| 4 | 43.4463 | 6.1136 | 1.497 / 81.6 | element 3 |
| 5 | 211.4501 | d5 | air |  |
| 6 | -64.0596 | 0.9 | 1.7567 / 36.3 | element 4 |
| 7 | 22.895 | 2.8977 | 1.82114 / 24.1 | element 5 |
| 8 | 249.9292 | 1 | air |  |
| 9 | -340.8329 | 1.1337 | 1.7567 / 36.3 | element 6 |
| 10 | 25.3254 | 2.1077 | 1.84666 / 23.8 | element 7 |
| 11 | 68.8291 | d11 | air |  |
| 12 | infinity | 1.4 | air | stop |
| 13 | 2150.0734 | 1.4435 | 1.5938 / 61.4 | element 8 |
| 14 | -69.2945 | 0.101 | air |  |
| 15 | 48.2019 | 2.2998 | 1.5254 / 70.5 | element 9 |
| 16 | -30.6398 | 0.75 | 1.83918 / 23.9 | element 10 |
| 17 | -94.6695 | d17 | air |  |
| 18 | 234.4311 | 1.5758 | 1.497 / 81.6 | element 11 |
| 19 | -113.3795 | 10.2084 | air |  |
| 20 | 117.935 | 1.742 | 1.71852 / 33.5 | element 12 |
| 21 | -186.9762 | d21 | air |  |
| 22 | -49.7205 | 0.7743 | 1.497 / 81.4 | element 13 |
| 23 | 35.465 | d23 | air |  |
| 24 | infinity | 4.1999 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.968 | air |  |
| 26 | infinity | 0 | air |  |
| 27 | infinity | 0.05779 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.211 | mm | 0.165 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.05779 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.2431 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 89.3336 | mm | 0.357 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.15305 | mm | 0.0447 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.0701 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 193.7326 | mm | 0.775 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -0.10748 | mm | 0.0969 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2335 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
