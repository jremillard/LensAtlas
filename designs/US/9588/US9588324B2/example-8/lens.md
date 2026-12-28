# Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-8
- source: US9588324B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 9 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 3.5 | 13.21 | 5.99 | 0.5 |
| 2 | 21.04 | 2.2 | 27.345 | 7.93 | 4.31 | 6.29 | 3.18 | 9.04 |
| 3 | 35.71 | 2.42 | 16.805 | 12.44 | 3.5 | 0.85 | 1.86 | 20.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.908 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 43.931 | 4.48 | 1.72916 / 54.68 | element 2 |
| 3 | 642.947 | d3 | air |  |
| 4 | -118.552 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 13.345 | 6.37 | air | asphere |
| 6 | 113.708 | 2.56 | 2.0017 / 20.6 | element 4, asphere |
| 7 | -51.181 | d7 | air | asphere |
| 8 | -18.25 | 1.11 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -60.808 | d9 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 18.951 | 6.62 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -50.87 | 3.85 | air | asphere |
| 13 | 27.994 | 6.42 | 1.59201 / 67.02 | element 7 |
| 14 | -14.905 | 0.7 | 1.92286 / 20.88 | element 8 |
| 15 | -69.043 | 1.86 | air |  |
| 16 | -78.909 | 0.7 | 1.85135 / 40.1 | element 9 |
| 17 | 14.281 | 6.36 | 1.58313 / 59.38 | element 10 |
| 18 | -18.294 | d18 | air | asphere |
| 19 | -66.732 | 3.55 | 1.94595 / 17.98 | element 11 |
| 20 | -18.436 | 0.81 | air |  |
| 21 | -15.123 | 0.8 | 1.85135 / 40.1 | element 12 |
| 22 | -179.93 | d22 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 3.39711E-05 | -1.17508E-07 | 1.57393E-10 |
| 5 | 0 | 5.97555E-06 | 1.30513E-07 | 0 |
| 6 | 0 | -3.25517E-06 | -6.64755E-09 | 3.15978E-10 |
| 7 | 0 | -9.90464E-06 | -6.8072E-08 | 0 |
| 8 | 0 | 1.28033E-05 | 6.52437E-08 | 0 |
| 11 | 0 | -1.22332E-05 | 8.69958E-09 | 7.15023E-12 |
| 12 | 0 | 2.27748E-05 | -2.40824E-08 | 0 |
| 18 | 0 | 1.02765E-04 | -2.95451E-08 | 2.16311E-09 |
| 22 | 0 | -5.61994E-05 | 7.26066E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
