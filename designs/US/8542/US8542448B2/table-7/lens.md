# Miniature camera lens, 5 elements, 7.96 mm, f/2.8

- lens: US8542448B2/table-7
- source: US8542448B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.96
- f_number: 2.8
- half_field_deg: 38.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.96 mm
at f/2.8.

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
- Half field: 38.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 4.0688 | 0.8756 | 1.68986 / 53.2 | element 1, asphere |
| 3 | 24.5034 | 0.104 | air | asphere |
| 4 | 9.3035 | 0.625 | 1.63171 / 23.3 | element 2, asphere |
| 5 | 3.872 | 0.6558 | air | asphere |
| 6 | 8.4124 | 0.8342 | 1.53112 / 55.4 | element 3, asphere |
| 7 | 35.8662 | 1.3253 | air | asphere |
| 8 | -4.4939 | 0.9991 | 1.53112 / 55.4 | element 4, asphere |
| 9 | -2.4337 | 0.1 | air | asphere |
| 10 | 7.305 | 1.477 | 1.50956 / 56.5 | element 5, asphere |
| 11 | 2.3719 | 1.321 | air | asphere |
| 12 | infinity | 0.3 | 1.51825 / 64.1 |  |
| 13 | infinity | 1.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.2122284 | -1.5057807E-03 | -2.2107536E-03 | -7.347493E-03 | 6.0331257E-03 | 2.1144551E-03 | -1.0165627E-02 | 7.7075002E-03 |
| 3 | 17.289343 | 4.7407067E-03 | -5.7994622E-02 | 5.8178534E-02 | -2.958651E-02 | 2.0636195E-02 | -1.2124699E-02 | 2.1349228E-03 |
| 4 | -101.01835 | 1.3420775E-02 | -8.0098025E-02 | 8.3541109E-02 | -3.7891305E-02 | 2.8034089E-02 | -2.0452606E-02 | 5.2902791E-03 |
| 5 | 0.98549655 | 1.0124422E-02 | -5.4319057E-02 | 3.9679527E-02 | -1.1224996E-02 | 6.4952744E-03 | -4.958992E-03 | 7.2215945E-04 |
| 6 | 3.9531421 | 8.3335023E-04 | -8.9482697E-03 | -9.2401559E-03 | 4.9876241E-03 | 4.7325528E-03 | -4.9998281E-03 | 2.0728521E-03 |
| 7 | 98.936912 | 4.9939593E-03 | -7.646854E-03 | -6.3549072E-04 | -1.4512379E-03 | 1.6161319E-03 | -1.049011E-03 | 5.8014377E-04 |
| 8 | -15.655636 | 1.1573814E-03 | 3.8967214E-03 | 4.9401519E-03 | -5.3075985E-03 | 7.5948507E-04 | 1.2623058E-04 | 5.9807614E-06 |
| 9 | -5.9646002 | -1.2942118E-02 | 2.5496719E-03 | 3.0221343E-03 | -1.1129269E-04 | -4.212421E-04 | 3.3130115E-05 | -2.9970904E-06 |
| 10 | -20.922784 | -4.7914394E-03 | -1.1877572E-02 | 1.5464871E-03 | -5.4590434E-05 | 2.2878382E-04 | -6.1714785E-05 | 5.8261132E-06 |
| 11 | -7.2697237 | 1.033306E-02 | -2.1767729E-02 | 7.9319562E-03 | -1.0233669E-03 | -2.8570481E-04 | 1.4561774E-04 | -2.5069615E-05 |

| surface | A10 |
|---|---|
| 2 | -1.9458445E-03 |
| 3 | 2.1382799E-04 |
| 4 | -5.9699432E-05 |
| 5 | 1.803424E-04 |
| 6 | -3.637019E-04 |
| 7 | -1.0568181E-04 |
| 8 | -2.1291657E-05 |
| 9 | 3.031399E-06 |
| 10 | -2.3414412E-07 |
| 11 | 1.6142387E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.96 | mm | 0.0318 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.95 | mm | 0.0556 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.99 | mm | 0.0879 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.48 | mm | 0.164 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.56 | mm | 0.0685 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
