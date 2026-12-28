# Miniature camera lens, 6 elements, 3.788 mm, f/2.1

- lens: US10353181B1/embodiment-3
- source: US10353181B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.788
- f_number: 2.1
- half_field_deg: 38.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.788 mm at f/2.1, with a half field of
38.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.36 | 0.245 | 2.0018 / 19.32 | 1 in the patent, element 1, asphere |
| 3 | 1.655 | 0.055 | air | 2 in the patent, asphere |
| 4 | 1.341 | 0.615 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -35.135 | 0.477 | air | 4 in the patent, asphere |
| 6 | 4.185 | 0.234 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 2.786 | 0.46 | air | 6 in the patent, asphere |
| 8 | -1.648 | 0.361 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | -1.714 | 0.031 | air | 8 in the patent, asphere |
| 10 | 2.92 | 0.947 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.145 | 0.389 | air | 10 in the patent, asphere |
| 12 | -2.124 | 0.23 | 1.882 / 37.22 | 11 in the patent, element 6, asphere |
| 13 | 4.144 | 0.147 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.162 | 6.0258E-02 | -9.1849E-02 | -4.0082E-02 | 1.1546E-01 | -1.6047E-02 | -1.2909E-01 | 8.3334E-02 |
| 3 | -15.809 | 4.0341E-02 | -1.4537E-02 | -1.5065E-01 | 1.2634E-01 | 5.7583E-02 | -1.5584E-01 | 7.1855E-02 |
| 4 | -10.422 | 1.3648E-01 | 1.1611E-02 | -7.8591E-02 | 6.0389E-02 | 2.1858E-02 | -2.9636E-02 | 2.9393E-03 |
| 5 | 99 | -4.7407E-02 | 3.5286E-02 | 2.1555E-02 | -1.0367E-02 | 3.8535E-02 | -2.3572E-02 | -9.416E-03 |
| 6 | -0.63218 | -2.8859E-01 | -2.9855E-02 | 8.6677E-02 | -6.0682E-02 | 2.6559E-02 | 1.1895E-01 | -1.0344E-01 |
| 7 | -0.29874 | -2.1716E-01 | 3.4961E-02 | -2.2312E-02 | 2.1387E-02 | 2.236E-02 | -7.982E-03 | -4.7238E-03 |
| 8 | 0.69979 | 2.3095E-01 | -9.9451E-02 | -5.6059E-03 | -7.6013E-03 | 4.7292E-03 | 6.542E-03 | 1.2784E-03 |
| 9 | -5.1336 | -1.7734E-02 | -1.8206E-02 | -3.8275E-03 | -2.7793E-03 | -2.4071E-04 | 1.5203E-03 | 3.6007E-04 |
| 10 | -2.2089 | -5.0774E-02 | 1.266E-02 | -1.9147E-03 | -1.755E-04 | -1.0073E-05 | 1.5679E-05 | -1.4069E-06 |
| 11 | -0.40248 | 8.2286E-02 | -1.4477E-02 | 8.5163E-04 | 3.8834E-05 | -2.1039E-05 | 2.3218E-07 | 0 |
| 12 | -4.9106 | -3.6428E-02 | 4.2842E-03 | 6.5874E-04 | -3.0464E-05 | -1.877E-05 | -2.6436E-06 | 6.2277E-07 |
| 13 | -39.329 | -3.2132E-02 | 4.1502E-03 | -2.9054E-04 | -1.3931E-05 | 3.862E-06 | 3.1654E-08 | -3.5846E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.788 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.155 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- Surface 8 A16 is misprinted '1 2784E-03' and read as 0.0012784.
