# Zoom lens, 16 elements, 7.1 to 13.8 mm, f/4.12

- lens: US8085475B2/example-6
- source: US8085475B2
- example: Numerical Example 6, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 13.8
- f_number: 4.12
- half_field_deg: 59.27 to 38.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 4 aspheric surfaces. The focal length is 7.1 to
13.8 mm at f/4.12, with a half field of 59.27 to 38.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d13 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 7.1 | 4.12083 | 59.2702 | 19.1587 | 5.5 | 1.5722 | 19.165695 |
| 2 | 9.7001 | 4.12002 | 49.3156 | 9.3837 | 5.1916 | 5.5618 | 20.014678 |
| 3 | 13.8001 | 4.12038 | 38.2059 | 3.0374 | 1.35 | 7.7612 | 24.612473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.261 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 19.236 | 7.0529 | air |  |
| 3 | 43.3324 | 2 | 1.8047 / 41 | element 2, asphere |
| 4 | 17.3519 | 4.411 | air |  |
| 5 | 30.059 | 1 | 1.8042 / 46.5 | element 3 |
| 6 | 11.7051 | 7.3765 | air |  |
| 7 | -36.0187 | 1.5 | 1.60602 / 57.4 | element 4 |
| 8 | -132.9595 | 0.2 | air | asphere |
| 9 | 26.6314 | 2.3162 | 1.92286 / 20.9 | element 5 |
| 10 | 57.6056 | d10 | air |  |
| 11 | 50.1633 | 1.5552 | 1.684 / 31.3 | element 6, asphere |
| 12 | -748.5727 | 4.2208 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 21.6273 | 2.9653 | 1.5592 / 53.9 | element 7 |
| 15 | -13.5882 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 21.6025 | 2.4111 | 1.84666 / 23.8 | element 9 |
| 17 | -29.875 | 0.15 | air |  |
| 18 | 36.4653 | 1.9548 | 1.497 / 81.6 | element 10 |
| 19 | -40.3941 | 0.7 | 1.8061 / 33.3 | element 11 |
| 20 | 11.7598 | 3.6188 | 1.497 / 81.6 | element 12 |
| 21 | -50.5428 | 0.6872 | air |  |
| 22 | -137.6594 | 1.8128 | 1.58913 / 61.3 | element 13 |
| 23 | -31.5495 | d23 | air |  |
| 24 | -52.4727 | 0.7 | 1.7552 / 27.5 | element 14 |
| 25 | 75.521 | 3.3687 | 1.56384 / 60.8 | element 15 |
| 26 | -18.57 | 0.15 | air |  |
| 27 | 106.0539 | 1.2 | 1.8047 / 41 | element 16 |
| 28 | 43.2176 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.85974E-05 | -5.79936E-08 | -1.32058E-11 | 1.06809E-12 | -2.06927E-15 |
| 8 | 0 | 1.93728E-06 | -3.18981E-07 | 1.51649E-09 | 8.06356E-13 | -1.02174E-13 |
| 11 | 0 | -1.75155E-05 | -2.03856E-07 | 7.42728E-09 | 0 | 0 |
| 28 | 0 | 4.70983E-05 | 3.70787E-07 | -1.10328E-08 | 2.06027E-10 | -1.42704E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.1 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.16608 | mm | 0.0767 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.2702 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 9.7001 | mm | 0.0388 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.01519 | mm | 0.0801 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 13.8001 | mm | 0.0552 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.61319 | mm | 0.0985 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
