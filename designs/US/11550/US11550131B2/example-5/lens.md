# Miniature camera lens, 6 elements, 4.94 mm, f/1.39

- lens: US11550131B2/example-5
- source: US11550131B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.94
- f_number: 1.39
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length;
the table gives 4.991 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1253.918 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4334 | air | 0 in the patent, stop |
| 2 | 2.5939 | 0.699 | 1.59 / 61 | 1 in the patent, element 1, asphere |
| 3 | 4.0272 | 0.2509 | air | 2 in the patent, asphere |
| 4 | 4.5129 | 0.6859 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -25.4077 | 0.0345 | air | 4 in the patent, asphere |
| 6 | 5.4978 | 0.2645 | 1.67 / 18.5 | 5 in the patent, element 3, asphere |
| 7 | 3.0323 | 0.5928 | air | 6 in the patent, asphere |
| 8 | -52.7027 | 0.6803 | 1.72 / 37.5 | 7 in the patent, element 4, asphere |
| 9 | -72.0265 | 0.3566 | air | 8 in the patent, asphere |
| 10 | 2.4779 | 0.5923 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 3.8526 | 0.4667 | air | 10 in the patent, asphere |
| 12 | 2.2246 | 0.5704 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.4676 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.1265 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6622 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.3261 | 0.06887 | -0.048779 | 0.02623 | -0.01039 | 0.002114 | -0.00016005 |  |  |  |
| 3 | -8.0149 | -0.01575 | -0.0094718 | -0.00046 | 0.002295 | -0.00068 | 7.8794e-05 |  |  |  |
| 4 | -18.6059 | -0.00032 | -0.012041 | -0.00565 | 0.00903 | -0.00287 | 0.00028514 |  |  |  |
| 5 | -49.7083 | 0.018791 | -0.063938 | 0.047068 | -0.01854 | 0.003786 | -0.00031759 |  |  |  |
| 6 | -46.0113 | 0.022335 | -0.066118 | 0.04623 | -0.01972 | 0.005197 | -0.00055887 |  |  |  |
| 7 | -7.5334 | -0.00133 | 0.0004679 | -0.01028 | 0.00919 | -0.00333 | 0.00057826 |  |  |  |
| 8 | -68.831 | -0.03083 | 0.01571 | -0.01648 | 0.011324 | -0.00547 | 0.0013359 | -0.00011 |  |  |
| 9 | -68.9 | -0.07021 | 0.026625 | -0.01422 | 0.006774 | -0.00229 | 0.00042501 | -2.7e-05 |  |  |
| 10 | 0 | -0.08895 | 0.00124 | 0.024259 | -0.06082 | 0.054631 | -0.02645 | 0.007109 | -0.00098 | 5.4201e-05 |
| 11 | 0 | -0.07888 | 0.11084 | -0.13093 | 0.082522 | -0.032439 | 0.008102 | -0.00123 | 0.000103 | -3.6507e-06 |
| 12 | -0.6464 | -0.40903 | 0.21433 | -0.098964 | 0.038497 | -0.01043 | 0.001811 | -0.00019 | 1.13e-05 | -2.8458e-07 |
| 13 | -3.5473 | -0.20161 | 0.11225 | -0.04616 | 0.012727 | -0.0021724 | 0.000213 | -1e-05 | 9.44e-08 | 6.203e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.059 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Real rays leave a blur of 0.02 to 0.2 mm that grows with the field. No single wrong number
  explains it.
- Focal length: the table gives 4.991 mm and the patent prints 4.94. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
