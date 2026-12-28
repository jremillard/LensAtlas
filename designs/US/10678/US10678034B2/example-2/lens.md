# Zoom lens, 17 elements, 16.4 to 34 mm, f/2.9 to 2.89

- lens: US10678034B2/example-2
- source: US10678034B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.9 to 2.89
- half_field_deg: 53.8 to 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 17 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.9 to 2.89, with a half field of
53.8 to 30.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.9 | 53.8 | 25.186 | 7.484 | 3 | 12.405 | 27.338 |
| 2 | 23.5 | 2.89 | 40.4 | 11.39 | 7.667 | 11.823 | 6.515 | 34.304 |
| 3 | 34 | 2.89 | 30.1 | 2 | 5.628 | 16.426 | 1.2 | 48.377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.70823 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 13.373 | air | asphere |
| 3 | -200 | 1.8 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 150.01535 | 2.786 | air |  |
| 5 | -91.03331 | 1.7 | 1.49782 / 82.6 | element 3 |
| 6 | 143.99051 | 1.2 | air |  |
| 7 | 58.46345 | 4.345 | 1.7552 / 27.6 | element 4 |
| 8 | -434.09219 | d8 | air |  |
| 9 | 63.66223 | 3.791 | 1.57957 / 53.7 | element 5 |
| 10 | -122.54394 | 0.1 | air |  |
| 11 | 62.33486 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 22.85521 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 130.87641 | d13 | air |  |
| 14 | 64.13663 | 4.239 | 1.49782 / 82.6 | element 8 |
| 15 | -84.26911 | d15 | air |  |
| 16 | infinity | 3.263 | air | stop |
| 17 | -45.56608 | 1 | 1.804 / 46.6 | element 9 |
| 18 | 3172.2567 | 0.1 | air |  |
| 19 | 102.14214 | 2.827 | 1.84666 / 23.8 | element 10 |
| 20 | -141.92393 | 2 | air |  |
| 21 | -108.76161 | 1 | 1.804 / 46.6 | element 11 |
| 22 | 29.84706 | 3.696 | 1.80518 / 25.4 | element 12 |
| 23 | 110.495 | d23 | air | asphere |
| 24 | 33.4127 | 8.825 | 1.49782 / 82.6 | element 13 |
| 25 | -24.42987 | 1.5 | 1.8044 / 39.6 | element 14 |
| 26 | -40.93874 | 0.1 | air |  |
| 27 | 30.63415 | 1.5 | 1.801 / 34.9 | element 15 |
| 28 | 16.29239 | 13.887 | 1.49782 / 82.6 | element 16 |
| 29 | -35.27572 | 1.938 | air |  |
| 30 | -31.58375 | 2 | 1.80604 / 40.7 | element 17 |
| 31 | -200 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.06028E-06 | 1.59159E-09 | -7.12097E-12 | 6.57046E-15 |
| 2 | -1 | 6.6106E-06 | -1.49507E-09 | 8.61304E-11 | -2.65762E-13 |
| 3 | 0 | -3.92122E-06 | -4.32274E-09 | 3.03947E-11 | -1.42986E-13 |
| 23 | 0 | -1.67719E-06 | -3.27153E-09 | 3.18352E-11 | -8.3399E-14 |
| 31 | 0 | 8.8994E-06 | -7.38491E-09 | 2.38442E-11 | -1.8691E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.338 | mm | 0.109 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.8 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.304 | mm | 0.137 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.4 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.377 | mm | 0.194 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.1 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
