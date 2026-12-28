# Zoom lens, 13 elements, 16.564 to 33.914 mm, f/4.12

- lens: US12085700B2/example-3
- source: US12085700B2
- example: Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.564 to 33.914
- f_number: 4.12
- half_field_deg: 53.58 to 33.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, image capture device, and camera system". It has 13 elements and 4 aspheric surfaces. The
focal length is 16.564 to 33.914 mm at f/4.12, with a half field of 53.58 to 33.57 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5645 | 4.12335 | 53.582 | 22.0155 | 1.9469 | 4.5464 | 16.42419 |
| 2 | 22.3687 | 4.11303 | 44.0413 | 11.3658 | 1.193 | 4.2921 | 24.950439 |
| 3 | 33.9142 | 4.12447 | 33.5683 | 1 | 0.5 | 8.5836 | 37.78573 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.5538 | 2.5 | 1.77497 / 49.6 | element 1 |
| 2 | 19.9537 | 4.8698 | air |  |
| 3 | 31.2577 | 2.6 | 1.59387 / 61.1 | element 2 |
| 4 | 12.4409 | 12.9923 | air | asphere |
| 5 | -29.4975 | 1.5146 | 1.497 / 81.6 | element 3 |
| 6 | -410.1264 | 0.9538 | air |  |
| 7 | 65.0173 | 3.6639 | 1.87952 / 29.4 | element 4 |
| 8 | -144.9407 | d8 | air |  |
| 9 | 19.2258 | 0.85 | 1.95375 / 32.3 | element 5 |
| 10 | 12.5019 | 6.8837 | 1.70523 / 41 | element 6 |
| 11 | -548.2289 | 3.5743 | air | asphere |
| 12 | infinity | 2 | air | stop |
| 13 | 50.5743 | 0.8 | 1.90366 / 31.3 | element 7 |
| 14 | 11.0395 | 4.4021 | 1.59283 / 68.6 | element 8 |
| 15 | 82.3248 | 7.6627 | air |  |
| 16 | 35.8993 | 5.2738 | 1.5225 / 62.2 | element 9, asphere |
| 17 | -21.2461 | d17 | air | asphere |
| 18 | 79.8354 | 3.9661 | 1.92286 / 20.9 | element 10 |
| 19 | -37.985 | 0.8 | 1.90366 / 31.3 | element 11 |
| 20 | 22.2092 | d20 | air |  |
| 21 | 28.3584 | 6.4519 | 1.51742 / 52.1 | element 12 |
| 22 | -66.0583 | 1.2 | 2.001 / 29.1 | element 13 |
| 23 | 148.0976 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.422185 | -1.87704E-05 | 3.97883E-08 | -1.3686E-09 | 7.00329E-12 | -2.05342E-14 |
| 11 | 0 | 1.06752E-05 | -4.948E-08 | 5.02457E-10 | -3.90915E-12 | -4.06204E-24 |
| 16 | 0 | -2.00079E-05 | -4.55351E-08 | 4.52795E-10 | -1.80063E-12 | 0 |
| 17 | 0 | 6.17489E-06 | -9.32563E-08 | 3.00285E-10 | -1.52687E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5645 | mm | 0.0663 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.4234 | mm | 0.0657 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.582 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 22.3687 | mm | 0.0895 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.94933 | mm | 0.0998 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 33.9142 | mm | 0.136 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.78378 | mm | 0.151 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
