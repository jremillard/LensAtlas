# Camera lens, 7 elements, 29.19 mm, f/2.88

- lens: US9606330B2/example-1
- source: US9606330B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.19
- f_number: 2.88
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 2 aspheric surfaces. The focal length is 29.19 mm at f/2.88, with a half field of 25.9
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
- Half field: 25.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.297 | 0.8 | 1.5927 / 35.3 | element 1 |
| 2 | 7.557 | 3.04 | 1.91082 / 35.3 | element 2 |
| 3 | 122.738 | 1.22 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -15.443 | 0.7 | 1.5927 / 35.3 | element 3 |
| 6 | 6.416 | 5.06 | 1.62041 / 60.3 | element 4 |
| 7 | -9.746 | 0.6 | air |  |
| 8 | -7.554 | 2.8 | 1.58313 / 59.5 | element 5, asphere |
| 9 | -22.919 | 4.5 | air | asphere |
| 10 | -12.915 | 1.7 | 1.84666 / 23.8 | element 6 |
| 11 | -21.162 | 0.2 | air |  |
| 12 | -202.774 | 4.3 | 1.90366 / 31.3 | element 7 |
| 13 | -22.487 | 6 | air |  |
| 14 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 5.173894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 6.9622149E-03 | -1.7251603E-02 | 2.2394554E-02 | -1.5275629E-02 | 3.1350624E-03 | 2.6653676E-03 | -1.9393093E-03 |
| 9 | -1 | 6.2340893E-03 | -1.074383E-02 | 9.6956861E-03 | -3.9915108E-03 | -1.2002494E-04 | 8.1445534E-04 | -2.8017286E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 2.5998419E-04 | 1.7720892E-04 | -6.8579204E-05 | -9.9188983E-07 | 4.5920468E-06 | -6.0414099E-07 | -1.0345902E-07 |
| 9 | -3.9636624E-06 | 2.3185531E-05 | -4.0771733E-06 | -5.2082735E-07 | 2.3298727E-07 | -1.1418578E-08 | -4.3437939E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 2.8011243E-08 | -2.2694472E-10 | -4.0009448E-10 | 2.8985323E-11 |
| 9 | 5.8129007E-10 | 1.3062657E-11 | -6.2155182E-12 | 3.0227519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.19 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.01 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.9 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
