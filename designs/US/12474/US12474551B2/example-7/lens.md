# Camera lens, 10 elements, 30.286 mm, f/2.9

- lens: US12474551B2/example-7
- source: US12474551B2
- example: Example 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.286
- f_number: 2.9
- half_field_deg: 24.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 6 aspheric surfaces. The focal length is 30.286 mm at f/2.9, with a half field of
24.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270.32934 | 1 | 1.51633 / 64.06 | element 1, asphere |
| 2 | 11.64736 | 1.472 | air | asphere |
| 3 | 259.73884 | 0.962 | 1.51633 / 64.14 | element 2 |
| 4 | 15.02073 | 0.5 | air |  |
| 5 | 17.40981 | 6 | 1.95375 / 32.32 | element 3 |
| 6 | 439.01859 | 3 | air |  |
| 7 | infinity | 4.2 | air | stop |
| 8 | 24.01356 | 5 | 1.497 / 81.54 | element 4 |
| 9 | -30.58816 | 2.361 | air |  |
| 10 | -15.26252 | 3.739 | 1.77047 / 29.74 | element 5 |
| 11 | 25.53316 | 5.804 | 1.497 / 81.54 | element 6 |
| 12 | -19.82076 | 0.5 | air |  |
| 13 | 37.56274 | 5.314 | 1.6935 / 53.18 | element 7, asphere |
| 14 | -20.10107 | 1.5 | air | asphere |
| 15 | 1987.6697 | 1.743 | 1.98613 / 16.48 | element 8 |
| 16 | -56.37373 | 1.281 | air |  |
| 17 | -46.05653 | 0.85 | 1.88202 / 37.22 | element 9, asphere |
| 18 | 18.72967 | 13.937 | air | asphere |
| 19 | 52.7598 | 4.986 | 1.53996 / 59.73 | element 10 |
| 20 | -50.23753 | 21.487 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.6249366E-05 | 2.3602117E-06 | -1.131402E-07 | 4.546569E-09 | -1.292212E-10 | 2.0127899E-12 | -1.2572214E-14 |
| 2 | 0 | -9.6618862E-05 | 8.9697789E-08 | -3.7881533E-09 | 4.8346527E-09 | -3.5592836E-10 | 9.1096922E-12 | -8.0432873E-14 |
| 13 | 0 | -3.6111665E-05 | -2.8786739E-07 | 5.4285549E-09 | -1.3065874E-10 | 3.549085E-13 | 1.1583824E-14 | -1.3689382E-16 |
| 14 | 0 | 3.7560682E-06 | -1.6483E-07 | 5.3914712E-10 | -2.7276202E-11 | -3.9255839E-13 | 8.8726309E-15 | -6.9845257E-17 |
| 17 | 0 | 1.5772593E-05 | -2.0595856E-07 | -2.3497775E-10 | 5.4091083E-12 | -1.2628348E-13 | 7.337935E-15 | -6.4713887E-17 |
| 18 | 0 | 1.0359306E-05 | -2.0779291E-07 | -1.3049778E-09 | 8.9718792E-13 | 3.4758596E-13 | 1.4631674E-15 | -4.4604539E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.286 | mm | 0.121 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.94 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
