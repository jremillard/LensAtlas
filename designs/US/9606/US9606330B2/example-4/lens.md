# Camera lens, 7 elements, 27.13 mm, f/2.88

- lens: US9606330B2/example-4
- source: US9606330B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.13
- f_number: 2.88
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 2 aspheric surfaces. The focal length is 27.13 mm at f/2.88, with a half field of 27.6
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
| 1 | 28.154 | 0.8 | 1.5927 / 35.3 | element 1 |
| 2 | 6.844 | 3.04 | 1.883 / 40.8 | element 2 |
| 3 | 44.745 | 1.78 | air |  |
| 4 | infinity | 2.2 | air | stop |
| 5 | -11.727 | 0.7 | 1.7552 / 27.5 | element 3 |
| 6 | 29.071 | 2.67 | 1.83481 / 42.7 | element 4 |
| 7 | -9.058 | 0.6 | air |  |
| 8 | -6.804 | 1.99 | 1.58313 / 59.5 | element 5, asphere |
| 9 | -18.112 | 4.5 | air | asphere |
| 10 | -16.735 | 1.7 | 1.84666 / 23.8 | element 6 |
| 11 | -30.255 | 0.2 | air |  |
| 12 | 147.601 | 4.28 | 1.883 / 40.8 | element 7 |
| 13 | -27.296 | 6 | air |  |
| 14 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 4.456939 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 7.5466615E-03 | -1.7307527E-02 | 2.2393226E-02 | -1.5275929E-02 | 3.1350341E-03 | 2.6653658E-03 | -1.9393094E-03 |
| 9 | -1 | 6.7053702E-03 | -1.0708295E-02 | 9.6939563E-03 | -3.9915902E-03 | -1.2002676E-04 | 8.1445525E-04 | -2.8017287E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 2.5998419E-04 | 1.7720892E-04 | -6.8579204E-05 | -9.9188983E-07 | 4.5920468E-06 | -6.0414099E-07 | -1.0345902E-07 |
| 9 | -3.9636633E-06 | 2.3185531E-05 | -4.0771733E-06 | -5.2082735E-07 | 2.3298727E-07 | -1.1418578E-08 | -4.3437939E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 2.8011243E-08 | -2.2694472E-10 | -4.0009448E-10 | 2.8985323E-11 |
| 9 | 5.8129007E-10 | 1.3062657E-11 | -6.2155182E-12 | 3.0227519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.13 | mm | 0.109 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.6 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
