# Zoom lens, 12 elements, 10.3 to 29.1 mm, f/3.63 to 5.83

- lens: US9097881B2/example-4
- source: US9097881B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.63 to 5.83
- half_field_deg: 40.12 to 15.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method for
manufacturing zoom lens system". It has 12 elements and 3 aspheric surfaces. The focal length is
10.3 to 29.1 mm at f/3.63 to 5.83, with a half field of 40.12 to 15.78 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d23 |
|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.63 | 40.12 | 23.6823 | 0.96721 | 18.49472 |
| 2 | 17.3 | 4.35 | 25.59 | 9.7015 | 1.02197 | 26.58717 |
| 3 | 29.1 | 5.83 | 15.78 | 1.44017 | 0.99017 | 40.52334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1624 | 1.3 | 1.851348 / 40.1 | element 1 |
| 2 | 9.1533 | 5.6715 | air | asphere |
| 3 | 183.3314 | 1 | 1.882997 / 40.76 | element 2 |
| 4 | 16.4545 | 1.9218 | air |  |
| 5 | 22.9775 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 38.6113 | 0.2 | air |  |
| 7 | 19.9798 | 2 | 1.80809 / 22.79 | element 4 |
| 8 | 43.9471 | d8 | air |  |
| 9 | 18.8319 | 0.8 | 1.83441 / 37.28 | element 5, asphere |
| 10 | 10.9539 | 2 | 1.729157 / 54.66 | element 6 |
| 11 | 58.3204 | 4.45228 | air |  |
| 12 | infinity | 1.85 | air | stop |
| 13 | 20.4401 | 1.7293 | 1.48749 / 70.4 | element 7 |
| 14 | -55.3404 | 1.5 | air |  |
| 15 | 33.397 | 1.85 | 1.6172 / 54.01 | element 8 |
| 16 | -18.7603 | 1 | 1.755199 / 27.51 | element 9 |
| 17 | -59.2931 | 0.6 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -83.0798 | 0.8 | 1.8061 / 40.94 | element 10 |
| 20 | 13.0017 | 1.3 | 1.6779 / 55.4 | element 11 |
| 21 | 24.8837 | 1.358 | air |  |
| 22 | -266.4009 | 1.15 | 1.73077 / 40.51 | element 12 |
| 23 | -38.714 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3204 | -4.72344E-06 | 1.65253E-07 | -1.4879E-09 | -9.66922E-13 |
| 9 | 0 | -1.27907E-05 | -7.54124E-08 | 0 | 0 |
| 23 | -7.2766 | 6.20471E-05 | 5.84177E-07 | -2.35856E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.12 deg, position 1 | 8.25 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.49 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.59 deg, position 2 | 8.25 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.59 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.78 deg, position 3 | 8.25 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.52 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
