# Zoom lens, 10 elements, 3.643 to 10.42 mm, f/2.79 to 4.11

- lens: USRE39899E/example-1
- source: USRE39899E
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.643 to 10.42
- f_number: 2.79 to 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 10 elements and one
aspheric surface. The focal length is 3.643 to 10.42 mm at f/2.79 to 4.11. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.25.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.643 | 2.79 | 0.64 | 4.43 | 3.24 | 1.61 | 3.435592 |
| 2 | 6.31 | 3.22 | 2.95 | 2.13 | 2.25 | 2.3 | 3.731477 |
| 3 | 10.42 | 4.11 | 4.22 | 0.86 | 0.62 | 3.55 | 4.11009 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.446 | 0.79 | 1.84666 / 23.78 | element 1 |
| 2 | 26.028 | 2.63 | 1.48749 / 70.23 | element 2 |
| 3 | -37.648 | 0.12 | air |  |
| 4 | 9.745 | 2.16 | 1.6968 / 55.53 | element 3 |
| 5 | 41.109 | d5 | air |  |
| 6 | 49.306 | 0.56 | 1.7725 / 49.6 | element 4 |
| 7 | 3.668 | 1.97 | air |  |
| 8 | -6.439 | 0.56 | 1.48749 / 70.21 | element 5 |
| 9 | 7.824 | 1.19 | 1.84666 / 23.78 | element 6 |
| 10 | -92.465 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.726 | 1.29 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -15.28 | 0.1 | air |  |
| 14 | 5.743 | 1.73 | 1.72916 / 54.68 | element 8 |
| 15 | -8.215 | 0.2 | air |  |
| 16 | 17.851 | 0.46 | 1.84666 / 23.78 | element 9 |
| 17 | 2.797 | d17 | air |  |
| 18 | 6.406 | 1.07 | 1.72916 / 54.68 | element 10 |
| 19 | 21.794 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.218 | -3.12469E-03 | -2.0058E-04 | 2.58848E-05 | -3.98934E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.643 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.31 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.42 | mm | 0.0417 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, aspheric
  terms.
- Field: the patent prints this height for every position. Its plots are labelled with half angles
  of 33.21 and 12 degrees at the two ends of the zoom range.
