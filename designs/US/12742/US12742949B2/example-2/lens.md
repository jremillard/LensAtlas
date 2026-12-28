# Telephoto lens, 20 elements, 504.99 mm, f/5.8

- lens: US12742949B2/example-2
- source: US12742949B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 504.99
- f_number: 5.8
- half_field_deg: 2.44
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by SIGMA CORPORATION from the patent "Imaging optical system". It has 20 elements
with spherical surfaces only. The focal length is 504.99 mm at f/5.8, with a half field of 2.44
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.435 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.7884 | 9.2799 | 1.497 / 81.61 | element 1 |
| 2 | -2983.6838 | 1.3052 | air |  |
| 3 | 80.673 | 10.2729 | 1.437 / 95.1 | element 2 |
| 4 | 267.2084 | 3.7 | air |  |
| 5 | 88.2176 | 2.5 | 1.7725 / 49.63 | element 3 |
| 6 | 58.6143 | 3.0731 | air |  |
| 7 | 61.1979 | 9.64 | 1.437 / 95.1 | element 4 |
| 8 | 174.3498 | 18.5785 | air |  |
| 9 | -346.0581 | 2 | 1.7725 / 49.63 | element 5 |
| 10 | 96.0936 | 3.516 | air |  |
| 11 | 75.0504 | 9.2576 | 1.437 / 95.1 | element 6 |
| 12 | -256.0553 | 30.4691 | air |  |
| 13 | 179.2783 | 1.5 | 1.7725 / 49.63 | element 7 |
| 14 | 33.6244 | 7.0233 | 1.56732 / 42.84 | element 8 |
| 15 | 1876.25 | 4.9136 | air |  |
| 16 | 91.4634 | 2.6101 | 1.6727 / 32.17 | element 9 |
| 17 | 430.5662 | 1.5 | 1.7725 / 49.63 | element 10 |
| 18 | 52.4328 | 29.7949 | air |  |
| 19 | infinity | 8.9386 | air | stop |
| 20 | 47.24 | 3.5406 | 1.64769 / 33.84 | element 11 |
| 21 | -53.37 | 1 | 1.5941 / 60.47 | element 12 |
| 22 | 36.8596 | 2.7076 | air |  |
| 23 | -470.0733 | 0.9 | 1.883 / 40.81 | element 13 |
| 24 | 52.006 | 5.531 | air |  |
| 25 | 30.1323 | 4.7326 | 1.69895 / 30.05 | element 14 |
| 26 | -167.2045 | 4.5845 | air |  |
| 27 | -137.6655 | 1 | 1.92286 / 20.88 | element 15 |
| 28 | 20.9954 | 4.5531 | 1.72047 / 34.71 | element 16 |
| 29 | 95.3035 | 5.399 | air |  |
| 30 | 49.7673 | 7.9623 | 1.77047 / 29.74 | element 17 |
| 31 | -24.7722 | 1 | 1.881 / 40.14 | element 18 |
| 32 | 33.7336 | 5.5745 | 1.77047 / 29.74 | element 19 |
| 33 | -101.9666 | 2.4752 | air |  |
| 34 | -41.3845 | 1 | 1.91082 / 35.25 | element 20 |
| 35 | -88.8866 | 50.110232 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 504.99 | mm | 2.02 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 50.1169 | mm | 0.252 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
