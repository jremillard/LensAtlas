# Camera lens, 7 elements, 21.82 mm, f/2.88

- lens: US9606330B2/example-3
- source: US9606330B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.82
- f_number: 2.88
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 2 aspheric surfaces. The focal length is 21.82 mm at f/2.88, with a half field of 33.7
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
- Half field: 33.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.615 | 0.8 | 1.57099 / 50.8 | element 1 |
| 2 | 7.201 | 3.04 | 1.883 / 40.8 | element 2 |
| 3 | 128.41 | 0.67 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -12.618 | 0.7 | 1.76182 / 26.5 | element 3 |
| 6 | 8.489 | 3.57 | 1.83481 / 42.7 | element 4 |
| 7 | -8.118 | 0.6 | air |  |
| 8 | -5.744 | 1.75 | 1.58313 / 59.5 | element 5, asphere |
| 9 | -18.89 | 3.03 | air | asphere |
| 10 | -11.558 | 1.7 | 1.84666 / 23.8 | element 6 |
| 11 | -16.184 | 0.2 | air |  |
| 12 | 137.64 | 4.29 | 1.883 / 40.8 | element 7 |
| 13 | -26.601 | 6 | air |  |
| 14 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.389337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 8.5115783E-03 | -1.7354919E-02 | 2.2386685E-02 | -1.5276282E-02 | 3.13502E-03 | 2.6653653E-03 | -1.9393094E-03 |
| 9 | -1 | 7.8023027E-03 | -1.0689691E-02 | 9.6966097E-03 | -3.9914261E-03 | -1.2002001E-04 | 8.1445546E-04 | -2.8017286E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 2.5998419E-04 | 1.7720892E-04 | -6.8579204E-05 | -9.9188983E-07 | 4.5920468E-06 | -6.0414099E-07 | -1.0345902E-07 |
| 9 | -3.9636632E-06 | 2.3185531E-05 | -4.0771733E-06 | -5.2082735E-07 | 2.3298727E-07 | -1.1418578E-08 | -4.3437939E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 2.8011243E-08 | -2.2694472E-10 | -4.0009448E-10 | 2.8985323E-11 |
| 9 | 5.8129007E-10 | 1.3062657E-11 | -6.2155182E-12 | 3.0227519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.82 | mm | 0.0873 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.23 | mm | 0.0449 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.7 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
