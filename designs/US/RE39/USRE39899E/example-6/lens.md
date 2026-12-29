# Zoom lens, 8 elements, 2.478 to 7.162 mm, f/2.03 to 2.91

- lens: USRE39899E/example-6
- source: USRE39899E
- example: Example 6, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.478 to 7.162
- f_number: 2.03 to 2.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 8 elements and 2
aspheric surfaces. The focal length is 2.478 to 7.162 mm at f/2.03 to 2.91. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 2.478 | 2.03 | 0.38 | 6.07 | 3.25 | 1.3 | 2.826414 |
| 2 | 4.226 | 2.36 | 3.62 | 2.83 | 2.05 | 1.88 | 3.429516 |
| 3 | 7.162 | 2.91 | 5.92 | 0.56 | 0.56 | 2.14 | 4.651508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.758 | 1.55 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 8.156 | 0.47 | 1.84666 / 23.78 | element 2 |
| 4 | 3.02 | 2.04 | air |  |
| 5 | -10.317 | 0.38 | 1.48749 / 70.23 | element 3 |
| 6 | 3.905 | 1.69 | 1.84666 / 23.78 | element 4 |
| 7 | 15.206 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 6.594 | 1.28 | 1.58913 / 61.3 | element 5, asphere |
| 10 | -13.376 | 0.08 | air |  |
| 11 | 3.521 | 1.63 | 1.7725 / 49.6 | element 6 |
| 12 | 32.979 | 0.34 | 1.84666 / 23.78 | element 7 |
| 13 | 2.478 | d13 | air |  |
| 14 | 5.082 | 1.23 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -11.553 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -8.83776E-04 | -1.79814E-04 | 6.59986E-05 | -8.05802E-06 | 5.90942E-08 |
| 14 | 0 | -1.88373E-03 | -1.31653E-04 | 3.07847E-04 | 3.3087E-04 | 1.81422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.478 | mm | 0.00991 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 4.226 | mm | 0.0169 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 7.162 | mm | 0.0286 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 1.5 mm at position 1: no field angle is given for it.
- Image height 1.5 mm at position 2: no field angle is given for it.
- Image height 1.5 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- Field: the patent prints this height for every position.
- Edge of the field: with the printed numbers light gets to this image height only with very large
  aberrations. No single misprint was found that explains it, so the table stays as printed.
