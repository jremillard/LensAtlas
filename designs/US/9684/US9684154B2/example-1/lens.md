# Zoom lens, 16 elements, 10.3 to 97 mm, f/4.11 to 5.87

- lens: US9684154B2/example-1
- source: US9684154B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.11 to 5.87
- half_field_deg: 39.59 to 4.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 16 elements and 3 aspheric surfaces. The
focal length is 10.3 to 97 mm at f/4.11 to 5.87, with a half field of 39.59 to 4.59 degrees. The
table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.10582 | 39.58845 | 1.8 | 26.66538 | 2.21304 | 3.82473 | 13.049363 |
| 2 | 35 | 5.8908 | 12.47589 | 19.37763 | 7.08688 | 4.15113 | 1.88667 | 24.701685 |
| 3 | 60 | 5.89975 | 7.34848 | 32 | 5.31318 | 3.20959 | 2.82824 | 26.646761 |
| 4 | 97 | 5.86696 | 4.58728 | 35.69237 | 2.2 | 2.2 | 3.83771 | 36.953257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.7859 | 1.4 | 1.95 / 29.37 | element 1 |
| 2 | 32.5483 | 6.85 | 1.49782 / 82.52 | element 2 |
| 3 | 507.089 | 0.1 | air |  |
| 4 | 37.3347 | 4.85 | 1.882997 / 40.76 | element 3 |
| 5 | 300.9596 | d5 | air |  |
| 6 | 78.3556 | 1 | 1.8061 / 40.74 | element 4 |
| 7 | 8.1498 | 6.15 | air | asphere |
| 8 | -15.0638 | 1 | 1.882997 / 40.76 | element 5 |
| 9 | -111.9446 | 0.15 | air |  |
| 10 | 40.1532 | 3.6 | 1.80809 / 22.79 | element 6 |
| 11 | -17.3545 | 0.6 | air |  |
| 12 | -13.7038 | 1 | 1.90265 / 35.7 | element 7 |
| 13 | -22.0248 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 29.5784 | 1 | 2.00069 / 25.45 | element 8 |
| 16 | 18.6363 | 2.8 | 1.5168 / 64.1 | element 9 |
| 17 | -55.7763 | 2 | air |  |
| 18 | 24.2391 | 2.15 | 1.5168 / 64.1 | element 10 |
| 19 | 858.3278 | 0.1 | air |  |
| 20 | 17.6507 | 4.1 | 1.49782 / 82.52 | element 11 |
| 21 | -15.2742 | 1.9 | 1.95 / 29.37 | element 12 |
| 22 | -23.3096 | d22 | air |  |
| 23 | -14.7112 | 1.35 | 1.8061 / 40.74 | element 13, asphere |
| 24 | 31.5094 | 2.3 | 1.80809 / 22.79 | element 14 |
| 25 | -28.7594 | d25 | air |  |
| 26 | 32.3594 | 5.3 | 1.51612 / 63.84 | element 15, asphere |
| 27 | -5.738 | 1.9 | 1.90265 / 35.7 | element 16 |
| 28 | -44.3875 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1909 | -2.8147E-05 | -5.3506E-07 | 1.1552E-08 | -2.2019E-10 |
| 23 | -5.9782 | -5.8734E-05 | 1.1956E-06 | -1.7779E-08 | 9.8475E-11 |
| 26 | 19 | -8.2284E-05 | 4.9002E-06 | -8.0399E-08 | 6.7936E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.04939 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.58845 deg, position 1 | 7.97 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.70184 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.64686 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 36.9533 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
