# Zoom lens, 15 elements, 10.3 to 96.98 mm, f/3.5 to 5.67

- lens: US9625686B2/example-2
- source: US9625686B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 96.98
- f_number: 3.5 to 5.67
- half_field_deg: 39.85 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 15 elements and 2 aspheric surfaces. The
focal length is 10.3 to 96.98 mm at f/3.5 to 5.67, with a half field of 39.85 to 4.68 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.855 | 2.317 | 18.962 | 5.643 | 13.538394 |
| 2 | 49.99 | 5.2 | 8.95 | 38.392 | 5.444 | 3.306 | 36.000951 |
| 3 | 96.98 | 5.67 | 4.685 | 51.572 | 2.4 | 3.427 | 44.005601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.935 | 1.6 | 1.95366 / 30.27 | element 1 |
| 2 | 60.293 | 6.14 | 1.49782 / 82.51 | element 2 |
| 3 | -216.386 | 0.1 | air |  |
| 4 | 59.192 | 4.825 | 1.81023 / 46.17 | element 3 |
| 5 | 516.132 | d5 | air |  |
| 6 | 32.741 | 1.2 | 1.882997 / 40.76 | element 4, asphere |
| 7 | 8.577 | 4.007 | air |  |
| 8 | -15.726 | 1.2 | 1.83905 / 43.75 | element 5 |
| 9 | 46.418 | 0.1 | air |  |
| 10 | 21.908 | 3.623 | 1.84666 / 23.78 | element 6 |
| 11 | -16.185 | 0.601 | air |  |
| 12 | -11.861 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -33.094 | d13 | air |  |
| 14 | 24.8 | 2.781 | 1.754999 / 52.31 | element 8 |
| 15 | -39.736 | 0.5 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 14.646 | 3.397 | 1.49782 / 82.51 | element 9 |
| 18 | -19.677 | 1.2 | 1.852045 / 25.4 | element 10 |
| 19 | 69.922 | 2.144 | air |  |
| 20 | -879.676 | 1.2 | 1.802688 / 46.87 | element 11 |
| 21 | 8.771 | 2.765 | 1.876437 / 36.6 | element 12 |
| 22 | 23.971 | d22 | air |  |
| 23 | 17.538 | 3.382 | 1.49782 / 82.51 | element 13, asphere |
| 24 | -22.122 | 0.1 | air |  |
| 25 | 712.073 | 4.071 | 1.625207 / 37.14 | element 14 |
| 26 | -8.262 | 1.2 | 1.882997 / 40.76 | element 15 |
| 27 | -97.309 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.66E-05 | 1.53E-07 | -4.44E-09 | 5.56E-11 |
| 23 | 0 | -5.7E-05 | 6.19E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.54 | mm | 0.0542 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.855 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 96.98 | mm | 0.388 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.01 | mm | 0.176 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
