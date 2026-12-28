# Camera lens, 7 elements, 27.81 mm, f/2.88

- lens: US9606330B2/example-5
- source: US9606330B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.81
- f_number: 2.88
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 2 aspheric surfaces. The focal length is 27.81 mm at f/2.88, with a half field of 27.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.053 | 0.8 | 1.5927 / 35.3 | element 1 |
| 2 | 6.457 | 3.04 | 1.883 / 40.8 | element 2 |
| 3 | 30.578 | 2.14 | air |  |
| 4 | infinity | 2.44 | air | stop |
| 5 | -9.548 | 0.7 | 1.5927 / 35.3 | element 3 |
| 6 | 15.87 | 2.86 | 1.72916 / 54.7 | element 4 |
| 7 | -11.381 | 0.6 | air |  |
| 8 | -11.898 | 2.8 | 1.58313 / 59.5 | element 5, asphere |
| 9 | -20.798 | 4.39 | air | asphere |
| 10 | -18.45 | 1.52 | 1.80518 / 25.4 | element 6 |
| 11 | -64.769 | 0.2 | air |  |
| 12 | 100.01 | 4.27 | 1.90366 / 31.3 | element 7 |
| 13 | -29.001 | 6 | air |  |
| 14 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.426442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 7.0620023E-03 | -1.7499231E-02 | 2.2378175E-02 | -1.5275947E-02 | 3.1350874E-03 | 2.6653708E-03 | -1.9393091E-03 |
| 9 | -1 | 6.3586846E-03 | -1.1023944E-02 | 9.6878003E-03 | -3.9913235E-03 | -1.1999457E-04 | 8.1445734E-04 | -2.8017275E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 2.599842E-04 | 1.7720892E-04 | -6.8579204E-05 | -9.9188983E-07 | 4.5920468E-06 | -6.0414099E-07 | -1.0345902E-07 |
| 9 | -3.9636577E-06 | 2.3185531E-05 | -4.0771733E-06 | -5.2082735E-07 | 2.3298727E-07 | -1.1418578E-08 | -4.3437939E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 2.8011243E-08 | -2.2694472E-10 | -4.0009448E-10 | 2.8985323E-11 |
| 9 | 5.8129007E-10 | 1.3062657E-11 | -6.2155182E-12 | 3.0227519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.81 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.27 | mm | 0.0451 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.6 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
