# Miniature camera lens, 7 elements, 8.188 mm, f/1.75

- lens: US12687704B2/embodiment-2
- source: US12687704B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.188
- f_number: 1.75
- half_field_deg: 43.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 8.188 mm at f/1.75, with a
half field of 43.45 degrees.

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
- Half field: 43.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop in the patent, stop |
| 2 | 3.464 | 1.176 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 9.954 | 0.37 | air | 2 in the patent, asphere |
| 4 | 10.013 | 0.348 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 8.024 | 0.678 | air | 4 in the patent, asphere |
| 6 | -70.438 | 0.309 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 19.795 | 0.051 | air | 6 in the patent, asphere |
| 8 | 11.954 | 0.623 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -24.003 | 1.121 | air | 8 in the patent, asphere |
| 10 | 13.807 | 0.572 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 7.347 | 0.295 | air | 10 in the patent, asphere |
| 12 | 5.039 | 0.665 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -18.296 | 1.261 | air | 12 in the patent, asphere |
| 14 | 15.199 | 0.468 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 2.534 | 0.722 | air | 14 in the patent, asphere |
| 16 | infinity | 0.31 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.769 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.042208 | -0.0016122 | 0.0039328 | -0.0046162 | 0.0030053 | -0.001167 | 2.7717E-04 | -3.9503E-05 |
| 3 | -0.22571 | -0.001991 | -0.0022869 | 0.0036761 | -0.0029677 | 0.0014127 | -4.0421E-04 | 6.8943E-05 |
| 4 | -4.5728 | -0.0061343 | 0.0021569 | -0.0018866 | 0.0017082 | -8.3612E-04 | 2.5033E-04 | -4.4797E-05 |
| 5 | -1.1498 | -0.0038384 | 0.0027214 | -0.0037679 | 0.0038901 | -0.0022988 | 8.3164E-04 | -1.8016E-04 |
| 6 | 489.84 | -0.0038953 | -0.0050691 | 0.0020165 | -0.0014434 | 7.0132E-04 | -2.1566E-04 | 3.983E-05 |
| 7 | -996.96 | 0.0033091 | -0.013185 | 0.0065869 | -0.0024534 | 6.8011E-04 | -1.2835E-04 | 1.4192E-05 |
| 8 | -313.54 | 8.3994E-04 | -0.0085788 | 0.0025842 | 4.1848E-04 | -4.5706E-04 | 1.3523E-04 | -2.1391E-05 |
| 9 | 87.957 | -0.011167 | 0.0020126 | -0.001732 | 9.0242E-04 | -2.7298E-04 | 5.1441E-05 | -5.9221E-06 |
| 10 | 1.4362 | -0.019535 | 0.0016385 | 0.0030197 | -0.0022661 | 7.3367E-04 | -7.9464E-05 | -3.0147E-05 |
| 11 | -2.9253 | -0.020261 | -0.01621 | 0.015114 | -0.007307 | 0.00242 | -5.8265E-04 | 1.0333E-04 |
| 12 | -1.1994 | 0.031177 | -0.022867 | 0.0096614 | -0.0033611 | 8.6953E-04 | -1.6116E-04 | 2.1309E-05 |
| 13 | -124.44 | 0.045741 | -0.0070507 | -0.002184 | 0.0011684 | -2.6471E-04 | 3.7889E-05 | -3.7841E-06 |
| 14 | -0.022695 | -0.047784 | 0.0076976 | -0.0011391 | 1.4717E-04 | -1.2012E-05 | 4.6461E-07 | 7.5633E-09 |
| 15 | -0.99402 | -0.063417 | 0.014606 | -0.0029554 | 4.6757E-04 | -5.5096E-05 | 4.7645E-06 | -3.0153E-07 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 3.1089E-06 | -1.04E-07 | 0 |
| 3 | -6.4657E-06 | 2.5586E-07 | 0 |
| 4 | 4.4205E-06 | -1.878E-07 | 0 |
| 5 | 2.149E-05 | -1.0863E-06 | 0 |
| 6 | -3.912E-06 | 1.5903E-07 | 0 |
| 7 | -6.4943E-07 | -2.0455E-09 | 0 |
| 8 | 1.8231E-06 | -6.5864E-08 | 0 |
| 9 | 3.637E-07 | -8.8617E-09 | 0 |
| 10 | 1.5567E-05 | -3.522E-06 | 4.8628E-07 |
| 11 | -1.3514E-05 | 1.2972E-06 | -9.0101E-08 |
| 12 | -2.0235E-06 | 1.3871E-07 | -6.8321E-09 |
| 13 | 2.7507E-07 | -1.4789E-08 | 5.8548E-10 |
| 14 | -1.916E-09 | 1.1039E-10 | -3.6033E-12 |
| 15 | 1.3944E-08 | -4.6848E-10 | 1.1276E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.188 | mm | 0.0328 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.45 deg | 7.899 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
