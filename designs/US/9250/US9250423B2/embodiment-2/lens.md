# Zoom lens, 12 elements, 45.4 to 143.999 mm, f/4.16 to 5.59

- lens: US9250423B2/embodiment-2
- source: US9250423B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.4 to 143.999
- f_number: 4.16 to 5.59
- half_field_deg: 13.37 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.4 to 143.999 mm at f/4.16 to 5.59, with a half field of 13.37 to
4.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 45.3998 | 4.16074 | 13.3746 | 3.497 | 17.494 | 2.1312 | 8.068 |
| 2 | 80.8547 | 5.29334 | 7.4975 | 16.5038 | 6.6305 | 4.1244 | 16.9379 |
| 3 | 143.9986 | 5.58761 | 4.2325 | 41.5857 | 0.6676 | 1.6441 | 25.3811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.5711 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 33.3163 | 4.2095 | 1.5168 / 64.2 | element 2 |
| 3 | -271.9877 | d3 | air |  |
| 4 | -146.8185 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.2603 | 2.341 | 1.94595 / 18 | element 4 |
| 6 | 55.8991 | 1.2176 | air |  |
| 7 | -49.0162 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 85.0665 | d8 | air |  |
| 9 | 21.2453 | 3.1937 | 1.80998 / 40.9 | element 6 |
| 10 | -79.7556 | 0.2 | air | asphere |
| 11 | 14.211 | 3.5327 | 1.72916 / 54.7 | element 7 |
| 12 | -146.4471 | 1.4467 | 2.001 / 29.1 | element 8 |
| 13 | 11.1223 | 3.7113 | air |  |
| 14 | infinity | 5.1014 | air | stop |
| 15 | 17.5338 | 2.703 | 1.5176 / 63.5 | element 9 |
| 16 | -72.2488 | d16 | air | asphere |
| 17 | 111.2571 | 0.6 | 1.834 / 37.3 | element 10 |
| 18 | 16.8514 | d18 | air |  |
| 19 | -40.9281 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -521.6362 | 4.5933 | air |  |
| 21 | -132.8657 | 2.5156 | 1.84666 / 23.8 | element 12 |
| 22 | -29.6711 | 22.0563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.24416E-05 | 5.59677E-08 | -1.41124E-09 | 9.68825E-12 |
| 16 | 0 | 2.75014E-05 | -7.51585E-07 | 2.88021E-08 | -3.88866E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3998 | mm | 0.182 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.3746 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 80.8547 | mm | 0.323 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.4975 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 143.9986 | mm | 0.576 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2325 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
