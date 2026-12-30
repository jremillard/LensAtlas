# Zoom lens, 10 elements, 3.1 to 8 mm, f/1.26 to 1.8

- lens: US9880375B2/table-7
- source: US9880375B2
- example: TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 8
- f_number: 1.26 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.1 to 8 mm at
f/1.26 to 1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 3.1 | 1.26 | 16.87 | 4.91 | 0.5 |
| 2 | 4.98 | 1.4 | 6.24 | 2.74 | 2.81 |
| 3 | 8 | 1.8 | 0.5 | 0.5 | 6.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 322.085 | 0.85 | 1.81600 / 46.62 | element 1 |
| 2 | 8.066 | 5.61 | air |  |
| 3 | -12.777 | 0.8 | 1.43875 / 94.95 | element 2 |
| 4 | 9.692 | 7 | 1.72047 / 34.71 | element 3 |
| 5 | 293.330 | d5 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | 8.497 | 3 | 1.49700 / 81.55 | element 4, asphere |
| 8 | -25.115 | 0.3 | air | asphere |
| 9 | -45.720 | 3 | 1.49700 / 81.55 | element 5 |
| 10 | -8.636 | 0.8 | 1.75700 / 47.82 | element 6 |
| 11 | -13.130 | 0.15 | air |  |
| 12 | 21.441 | 0.8 | 1.75700 / 47.82 | element 7 |
| 13 | 6.865 | 0.52 | air |  |
| 14 | 7.805 | 3.5 | 1.59522 / 67.74 | element 8 |
| 15 | -11.124 | 0.3 | air |  |
| 16 | -9.727 | 0.8 | 1.61340 / 44.27 | element 9 |
| 17 | 6.344 | 4.5 | 1.59522 / 67.74 | element 10 |
| 18 | -20.284 | d18 | air |  |
| 19 | infinity | 2.78 | 1.51633 / 64.14 | prism, filter or cover glass |
| 20 | infinity | 2.5 | air |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.80522E-05 | 1.14454E-07 | 1.26956E-08 | 0 |
| 7 | 0 | -1.59433E-04 | -1.04267E-06 | 1.62384E-08 | -3.67473E-10 |
| 8 | 0 | 2.21594E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.0124 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.0295 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 4.98 | mm | 0.0199 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 8 | mm | 0.032 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0404 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
