# Miniature camera lens, 6 elements, 4.57 mm, f/1.93

- lens: US11573402B2/table-32
- source: US11573402B2
- example: Table 32, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 1.93
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table
gives 4.505 mm.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.497 | air | 0 in the patent, stop |
| 2 | 1.652 | 0.7341 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.9041 | 0.105 | air | 2 in the patent, asphere |
| 4 | 12.6968 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0182 | 0.3117 | air | 4 in the patent, asphere |
| 6 | 16.0189 | 0.4717 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 27.7368 | 0.1606 | air | 6 in the patent, asphere |
| 8 | 13.4664 | 0.2622 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 14.343 | 0.3831 | air | 8 in the patent, asphere |
| 10 | -67.9087 | 0.4995 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.352 | 0.6287 | air | 10 in the patent, asphere |
| 12 | -5.5944 | 0.4699 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 2.0028 | 0.5617 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2157 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -6.1843 | 0.17295 | -0.12869 | 0.13683 | -0.081078 | -0.047603 | 0.15443 | -0.1442 | 0.063798 | -0.011406 |
| 3 | 0.5982 | -0.0904 | 0.15501 | -0.33481 | 0.73866 | -1.1522 | 1.1135 | -0.63018 | 0.1895 | -0.023292 |
| 4 | 77.1962 | -0.15526 | 0.3 | -0.44488 | 0.93793 | -1.7799 | 2.1899 | -1.5811 | 0.61323 | -0.099039 |
| 5 | 3.3642 | -0.11177 | 0.43311 | -1.5163 | 5.2117 | -12.041 | 17.543 | -15.461 | 7.542 | -1.5584 |
| 6 | 88.0473 | -0.1014 | 0.089959 | -0.35478 | 0.96267 | -1.7493 | 1.8566 | -1.0014 | 0.16098 | 0.040108 |
| 7 | 0 | -0.15331 | 0.12366 | -0.1371 | -0.12921 | 0.67553 | -1.0912 | 0.92312 | -0.40258 | 0.070747 |
| 8 | 0 | -0.24127 | 0.14287 | -0.10349 | 0.029564 | 0.086735 | -0.20756 | 0.21628 | -0.10434 | 0.018499 |
| 9 | -22.3137 | -0.19287 | 0.088377 | -0.052723 | 0.040539 | -0.031218 | 0.013091 | 0.0030186 | -0.0039051 | 0.00079143 |
| 10 | 0 | -0.032177 | -0.087345 | 0.19279 | -0.27875 | 0.24282 | -0.1309 | 0.042344 | -0.007407 | 0.00053351 |
| 11 | -1.3291 | 0.0082943 | -0.032695 | 0.076535 | -0.085966 | 0.052259 | -0.017855 | 0.0034386 | -0.00034894 | 1.4506e-05 |
| 12 | -0.5406 | -0.28881 | 0.26478 | -0.15744 | 0.062399 | -0.01582 | 0.0025284 | -0.00024691 | 1.3476e-05 | -3.1537e-07 |
| 13 | -18.4233 | -0.10647 | 0.060785 | -0.022415 | 0.0048125 | -0.00052534 | 4.9031e-06 | 5.3399e-06 | -5.3148e-07 | 1.6498e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.074 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.2157 | mm | 0.09 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 4.505 mm and the patent prints 4.57. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
