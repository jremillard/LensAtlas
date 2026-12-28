# Wide-angle lens, 11 elements, 10.341 mm, f/2.88

- lens: US12443007B2/example-4
- source: US12443007B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.341
- f_number: 2.88
- half_field_deg: 56.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 10.341 mm at f/2.88, with a half field
of 56.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.28354 | 1 | 1.883 / 39.22 | element 1 |
| 2 | 13.15783 | 2 | air |  |
| 3 | 27.88073 | 2 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 9.9247 | 4.659 | air | asphere |
| 5 | 23.25815 | 1.442 | 1.51633 / 64.14 | element 3 |
| 6 | 9.95333 | 5.716 | air |  |
| 7 | -14.8134 | 2 | 1.68948 / 31.02 | element 4, asphere |
| 8 | -13.67934 | 1.5 | air | asphere |
| 9 | 29.6186 | 6.74 | 1.51742 / 52.43 | element 5 |
| 10 | 13.32631 | 3.711 | 1.48749 / 70.44 | element 6 |
| 11 | -15.14585 | 0.75 | air |  |
| 12 | infinity | 11.266 | air | stop |
| 13 | 25.8188 | 1 | 1.883 / 39.22 | element 7 |
| 14 | 10.22578 | 2.373 | 1.71736 / 29.52 | element 8 |
| 15 | 23.26511 | 0.114 | air |  |
| 16 | 15.84898 | 2.978 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -58.59912 | 0.721 | air | asphere |
| 18 | 24.75085 | 1 | 1.963 / 24.11 | element 10 |
| 19 | 10.14308 | 4.134 | 1.52841 / 76.45 | element 11 |
| 20 | -221.81751 | 12.647 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.6851326E-04 | -1.1135318E-05 | -1.3372071E-06 | 8.6387783E-08 | 7.605668E-09 | -1.150565E-10 | -4.6841411E-11 |
| 4 | 0 | 2.6098418E-04 | 1.3361855E-06 | -3.2692693E-06 | 2.9150149E-07 | -1.2134103E-08 | 1.352125E-09 | 1.4021694E-10 |
| 7 | 0 | -1.1325298E-04 | 0 | 8.1244265E-07 | 0 | -8.4292067E-09 | 0 | 3.0624136E-11 |
| 8 | 0 | -5.878548E-05 | 0 | 6.3708659E-07 | 0 | -6.2880744E-09 | 0 | 2.694782E-11 |
| 16 | 0 | 2.0520359E-05 | 0 | 1.5370532E-07 | 0 | 1.2939493E-09 | 0 | -4.767335E-11 |
| 17 | 0 | 5.4596044E-05 | 0 | -1.8025519E-08 | 0 | 3.4813048E-09 | 0 | -8.4368736E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 2.5090626E-13 | 1.0814883E-13 |
| 4 | -1.4283715E-11 | -3.6594459E-13 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.341 | mm | 0.0414 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.911 | mm | 0.0676 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
