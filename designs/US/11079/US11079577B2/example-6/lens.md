# Zoom lens, 13 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-6
- source: US11079577B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.65 to 16.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 13 elements and 3
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.65 to
16.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.65 | 64.909 | 2.2 | 22.896 | 8.047 | 6.853 | 14.189234 |
| 2 | 50 | 2.92 | 22.94 | 10.197 | 12.573 | 13.304 | 19.43 | 11.181 | 20.409587 |
| 3 | 67.9 | 2.92 | 16.82 | 2.263 | 28.831 | 11.893 | 19.884 | 8.344 | 24.73325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.2015 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 30.9799 | 13.41 | air | asphere |
| 3 | 1201.6909 | 2.1 | 1.59349 / 66.99 | element 2 |
| 4 | 36.4155 | 6.936 | 2.001 / 29.14 | element 3 |
| 5 | 81.5436 | d5 | air |  |
| 6 | 124.3745 | 6.555 | 1.804 / 46.6 | element 4 |
| 7 | -55.7538 | 1.5 | 1.72825 / 28.38 | element 5 |
| 8 | -633.0468 | 1 | air |  |
| 9 | 44.9659 | 1.5 | 1.85 / 27.03 | element 6 |
| 10 | 27.3358 | 10.99 | 1.59319 / 67.9 | element 7 |
| 11 | -89.5168 | d11 | air |  |
| 12 | infinity | 2.562 | air | stop |
| 13 | -58.2664 | 1.3 | 1.68893 / 31.16 | element 8 |
| 14 | 20.8969 | 4.742 | 1.80809 / 22.74 | element 9 |
| 15 | 201.5296 | d15 | air |  |
| 16 | 52.2605 | 6.9 | 1.48749 / 70.31 | element 10 |
| 17 | -26.1209 | 1.3 | 1.69895 / 30.13 | element 11 |
| 18 | -72.754 | d18 | air |  |
| 19 | 130 | 4.2 | 1.58913 / 61.15 | element 12 |
| 20 | -100.4826 | d20 | air | asphere |
| 21 | -44.363 | 1.5 | 1.58913 / 61.15 | element 13, asphere |
| 22 | -412.9422 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.40299E-06 | 1.78453E-09 | -2.01869E-13 | 1.07948E-15 | 2.7451E-19 |
| 20 | 0 | 8.80591E-06 | -1.07404E-09 | 1.74456E-11 | -2.66494E-14 | 0 |
| 21 | 0 | 6.66893E-06 | -5.20154E-09 | 5.00802E-12 | -7.75803E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.65 deg, position 1 | 19.36 | mm | 0.387 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.41 | mm | 0.0816 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.73 | mm | 0.0989 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
