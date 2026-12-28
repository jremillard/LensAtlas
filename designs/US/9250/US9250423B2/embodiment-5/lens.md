# Zoom lens, 12 elements, 45.399 to 143.999 mm, f/4.16 to 5.73

- lens: US9250423B2/embodiment-5
- source: US9250423B2
- example: Embodiment 5, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.399 to 143.999
- f_number: 4.16 to 5.73
- half_field_deg: 13.46 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.399 to 143.999 mm at f/4.16 to 5.73, with a half field of 13.46 to
4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.3992 | 4.16016 | 13.4596 | 6.1405 | 17.4135 | 1.5296 | 17.9029 | 0.45 |
| 2 | 80.8542 | 5.26281 | 7.5471 | 20.6704 | 7.4566 | 4.2281 | 17.6768 | 7.9342 |
| 3 | 143.9986 | 5.72717 | 4.2736 | 43.7596 | 0.7128 | 1.8038 | 22.118 | 12.6612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1849 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 33.7608 | 4.2191 | 1.5168 / 64.2 | element 2 |
| 3 | -270.0544 | d3 | air |  |
| 4 | -154.8818 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.1619 | 2.2314 | 1.94595 / 18 | element 4 |
| 6 | 51.5285 | 1.1424 | air |  |
| 7 | -56.4033 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 76.0655 | d8 | air |  |
| 9 | 20.7663 | 3.0316 | 1.80998 / 40.9 | element 6 |
| 10 | -112.8143 | 0.3098 | air | asphere |
| 11 | 13.9246 | 3.5197 | 1.72916 / 54.7 | element 7 |
| 12 | -143.3072 | 1.4653 | 2.001 / 29.1 | element 8 |
| 13 | 11.1992 | 3.6692 | air |  |
| 14 | infinity | 2.5885 | air | stop |
| 15 | 22.235 | 1.9527 | 1.5176 / 63.5 | element 9 |
| 16 | -81.1935 | d16 | air | asphere |
| 17 | 40.2785 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.3496 | d18 | air |  |
| 19 | -22.9662 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -49.5464 | d20 | air |  |
| 21 | -64.502 | 2.1358 | 1.84666 / 23.8 | element 12 |
| 22 | -27.9623 | 18.3981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.26607E-05 | -1.30986E-09 | -2.91153E-10 | 1.7938E-12 |
| 16 | 0 | 1.30836E-05 | -2.06152E-07 | 6.9898E-09 | -7.37104E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3992 | mm | 0.182 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4596 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 80.8542 | mm | 0.323 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5471 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 143.9986 | mm | 0.576 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2736 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
