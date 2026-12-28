# Zoom lens, 15 elements, 10 to 100 mm, f/3.5 to 5.6

- lens: US9625686B2/example-1
- source: US9625686B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 100
- f_number: 3.5 to 5.6
- half_field_deg: 41.24 to 4.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 15 elements and 2 aspheric surfaces. The
focal length is 10 to 100 mm at f/3.5 to 5.6, with a half field of 41.24 to 4.65 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 3.5 | 41.245 | 2.301 | 19.357 | 6.26 | 13.251741 |
| 2 | 50.02 | 4.8 | 9.21 | 37.043 | 5.095 | 3.363 | 39.09934 |
| 3 | 100 | 5.6 | 4.65 | 53.748 | 2.4 | 3.524 | 42.514339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 459.647 | 1.6 | 1.95366 / 30.27 | element 1 |
| 2 | 57.423 | 6.819 | 1.49782 / 82.51 | element 2 |
| 3 | -154.085 | 0.1 | air |  |
| 4 | 56.956 | 5.161 | 1.878896 / 41.01 | element 3 |
| 5 | 569.648 | d5 | air |  |
| 6 | 38.479 | 1.2 | 1.882991 / 40.76 | element 4, asphere |
| 7 | 8.366 | 3.937 | air |  |
| 8 | -16.649 | 1.2 | 1.864046 / 41.96 | element 5 |
| 9 | 53.63 | 0.1 | air |  |
| 10 | 21.938 | 3.669 | 1.846659 / 23.78 | element 6 |
| 11 | -14.738 | 0.417 | air |  |
| 12 | -12.219 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -43.622 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 23.408 | 3.198 | 1.754999 / 52.31 | element 8 |
| 16 | -31.88 | 0.1 | air |  |
| 17 | 15.118 | 3.851 | 1.49782 / 82.51 | element 9 |
| 18 | -19.673 | 1.2 | 1.856445 / 26.89 | element 10 |
| 19 | 59.726 | 2.566 | air |  |
| 20 | -68.834 | 1.2 | 1.822803 / 45.06 | element 11 |
| 21 | 7.553 | 3.351 | 1.878191 / 37.36 | element 12 |
| 22 | 24.293 | d22 | air |  |
| 23 | 16.648 | 3.632 | 1.49782 / 82.51 | element 13, asphere |
| 24 | -23.75 | 0.1 | air |  |
| 25 | -553.763 | 4.361 | 1.57776 / 40.84 | element 14 |
| 26 | -8.231 | 1.2 | 1.882997 / 40.76 | element 15 |
| 27 | -42.498 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.54E-05 | -2.59E-08 | 3.23E-10 | 6.63E-12 |
| 23 | -1.3689 | -1.24E-05 | 6.5E-07 | -5.31E-09 | 1.67E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.25 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.245 deg, position 1 | 8.35 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50.02 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.1 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.51 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
