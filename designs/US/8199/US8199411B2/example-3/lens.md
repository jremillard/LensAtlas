# Zoom lens, 15 elements, 17.51 to 38.8 mm, f/4.1

- lens: US8199411B2/example-3
- source: US8199411B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 38.8
- f_number: 4.1
- half_field_deg: 52 to 28.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing the imaging lens". It has 15 elements and 4 aspheric surfaces. The
focal length is 17.51 to 38.8 mm at f/4.1, with a half field of 52 to 28.75 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 4.1 | 52 | 22.26 | 1 | 14.53 | 41.984388 |
| 2 | 24 | 4.1 | 42 | 11.66 | 5.59 | 9.95 | 49.149638 |
| 3 | 38.8 | 4.1 | 28.75 | 1.59 | 12.67 | 2.87 | 67.872597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.646 | 3.5 | 1.76684 / 46.8 | element 1, asphere |
| 2 | 19.739 | 12.5 | air | asphere |
| 3 | -539.637 | 0.25 | 1.55389 / 38.08 | element 2, asphere |
| 4 | -163.356 | 3 | 1.88183 / 40.58 | element 3 |
| 5 | 60.741 | 0.61 | air |  |
| 6 | 78.448 | 4.82 | 1.74736 / 44.94 | element 4 |
| 7 | 21.754 | 6.58 | 1.79075 / 26.83 | element 5 |
| 8 | 362.657 | d8 | air |  |
| 9 | 39.263 | 1.25 | 1.84767 / 24.1 | element 6 |
| 10 | 20.304 | 4.64 | 1.56733 / 49.37 | element 7 |
| 11 | -156.498 | 4.69 | air |  |
| 12 | 30.594 | 3.06 | 1.5134 / 65.05 | element 8 |
| 13 | -150.945 | d13 | air |  |
| 14 | infinity | 1.87 | air | stop |
| 15 | 455.2 | 1.36 | 1.86536 / 41.18 | element 9 |
| 16 | 31.319 | 3.31 | air |  |
| 17 | -21.513 | 1 | 1.62874 / 51.57 | element 10 |
| 18 | -103.94 | 0.17 | air |  |
| 19 | 117.993 | 2.85 | 1.84724 / 23.93 | element 11 |
| 20 | -47.729 | d20 | air |  |
| 21 | 29.259 | 7.81 | 1.49782 / 82.48 | element 12 |
| 22 | -60.528 | 0.13 | air |  |
| 23 | 62.727 | 1.01 | 1.84875 / 33.25 | element 13 |
| 24 | 26.012 | 11.02 | 1.48749 / 70.38 | element 14 |
| 25 | -25.881 | 0.2 | air |  |
| 26 | -25.368 | 1.3 | 1.85026 / 32.33 | element 15 |
| 27 | -71.523 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.79 | 0 | 8.222E-06 | 0 | -1.784E-08 | 0 | 2.418E-11 | 0 |
| 2 | -0.202 | -2.823E-06 | 5.117E-07 | -1.385E-06 | 7.438E-08 | 6.674E-10 | -1.955E-10 | 0 |
| 3 | -1.17 | 5.009E-05 | -1.583E-05 | 2.001E-07 | 3.67E-08 | 2.625E-10 | -1.999E-10 | -1.307E-12 |
| 27 | -5.426 | 2.057E-05 | 6.247E-06 | 3.689E-07 | -5.252E-09 | -1.105E-10 | 4.572E-11 | 0 |

| surface | A10 | A12 |
|---|---|---|
| 1 | -2.173E-14 | 1.172E-17 |
| 2 | 0 | 0 |
| 3 | 2.751E-13 | 0 |
| 27 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.98 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.15 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.87 | mm | 0.271 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.75 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
