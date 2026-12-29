# Miniature camera lens, 5 elements, 4.206 mm

- lens: US9599791B2/example-3
- source: US9599791B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.206
- f_number: 2.6
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.206 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53406 | 0.44 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 238.65781 | 0.042 | air | asphere |
| 3 | infinity | 0.155 | air | stop |
| 4 | -2.96613 | 0.2 | 1.63351 / 23.63 | element 2, asphere |
| 5 | -759.80458 | 0.403 | air | asphere |
| 6 | -664.50068 | 0.537 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -3.95955 | 0.466 | air | asphere |
| 8 | -2.70063 | 0.673 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.79191 | 0.99 | air | asphere |
| 10 | -1.88428 | 0.2 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 5.489 | 0.324 | air | asphere |
| 12 | infinity | 0.221 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.149 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 1 | -1.66743609 | 1.0899521E-01 | -2.292919E-01 | 5.9133435E-01 | -7.0084991E-01 | 3.9278956E-01 | -5.6994481E-02 |
| 2 | -4.2005614 | -1.8833678E-04 | 1.9145208E-01 | -6.4692458E-01 | 1.0544654E+00 | -8.2799922E-01 | 2.5229977E-01 |
| 4 | -17.630169 | 5.4942037E-02 | 2.2208239E-01 | -6.0925697E-01 | 5.7762477E-01 | -9.5799443E-02 | -9.7930725E-02 |
| 5 | 48.999992 | 2.450784E-01 | -5.9545797E-01 | 1.7086889E+00 | -2.6366571E+00 | 1.9688045E+00 | -4.58849E-01 |
| 6 | 9.000009 | -1.0412856E-01 | -1.9261653E-01 | 4.4038884E-01 | -3.8059883E-01 | -8.5993869E-02 | 2.4303519E-01 |
| 7 | -0.37035704 | -1.0759232E-01 | -2.3308625E-01 | 6.8227317E-01 | -1.0608557E+00 | 8.2955756E-01 | -2.4111249E-01 |
| 8 | 4.2145846 | -1.3597497E-02 | -5.0834909E-01 | 1.5418859E+00 | -2.3526786E+00 | 1.8336907E+00 | -5.4268502E-01 |
| 9 | -1.36638218 | -2.0560492E-02 | -9.9743182E-02 | 3.1416827E-01 | -4.6557181E-01 | 3.4760375E-01 | -9.8202444E-02 |
| 10 | -6.5038738 | -3.9556154E-01 | 3.9329205E-01 | -1.6565349E-01 | 1.0766008E-01 | -9.4354031E-02 | 2.7657063E-02 |
| 11 | -10.8708388 | -3.3750506E-01 | 4.620523E-01 | -3.1898802E-01 | 1.3786157E-01 | -4.047755E-02 | 5.8794457E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.206 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.619 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
