# Miniature camera lens, 7 elements, 8.614 mm, f/1.75

- lens: US12736780B2/embodiment-4
- source: US12736780B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.614
- f_number: 1.75
- half_field_deg: 41.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 8.614 mm at f/1.75, with a
half field of 41.76 degrees.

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
- Half field: 41.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop in the patent, stop |
| 2 | 3.391 | 1.7 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 9.728 | 0.25 | air | 2 in the patent, asphere |
| 4 | 11.835 | 0.542 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 10.107 | 0.652 | air | 4 in the patent, asphere |
| 6 | -101.211 | 0.236 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 37.759 | 0.032 | air | 6 in the patent, asphere |
| 8 | 27.558 | 0.655 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -327.97 | 0.796 | air | 8 in the patent, asphere |
| 10 | 11.513 | 0.719 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 6.948 | 0.151 | air | 10 in the patent, asphere |
| 12 | 5.089 | 0.635 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -44.141 | 1.044 | air | 12 in the patent, asphere |
| 14 | 10.977 | 1.018 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 2.498 | 0.35 | air | 14 in the patent, asphere |
| 16 | infinity | 0.31 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 1.067 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0055176 | -0.0013172 | 0.0036984 | -0.0045795 | 0.003012 | -0.0011706 | 2.7749E-04 | -3.9472E-05 |
| 3 | -2.4524 | -0.0029229 | -0.0023126 | 0.0036421 | -0.0029625 | 0.0014106 | -4.0406E-04 | 6.8901E-05 |
| 4 | -1.9963 | -0.0063262 | 0.0018119 | -0.0018607 | 0.0016906 | -8.3541E-04 | 2.5047E-04 | -4.48E-05 |
| 5 | 2.8445 | -0.003958 | 0.0027081 | -0.0037895 | 0.0038897 | -0.0022978 | 8.31E-04 | -1.8009E-04 |
| 6 | 1120.6 | -0.0058354 | -0.0048127 | 0.0020598 | -0.0014521 | 7.0318E-04 | -2.1544E-04 | 3.9838E-05 |
| 7 | -28.139 | 0.0040511 | -0.013377 | 0.0065512 | -0.0024513 | 6.8031E-04 | -1.2825E-04 | 1.4107E-05 |
| 8 | -71.187 | 0.0010122 | -0.0086344 | 0.0025673 | 4.0582E-04 | -4.5815E-04 | 1.3571E-04 | -2.1446E-05 |
| 9 | 4986.3 | -0.011565 | 0.0019097 | -0.0017585 | 9.0253E-04 | -2.7224E-04 | 5.1649E-05 | -5.951E-06 |
| 10 | 2.9665 | -0.015207 | 0.0011182 | 0.0030235 | -0.0022592 | 7.334E-04 | -7.948E-05 | -3.015E-05 |
| 11 | -1.7031 | -0.01973 | -0.016147 | 0.01511 | -0.0073072 | 0.00242 | -5.8265E-04 | 1.0333E-04 |
| 12 | -0.93703 | 0.030955 | -0.022888 | 0.0096636 | -0.0033611 | 8.6953E-04 | -1.6116E-04 | 2.1309E-05 |
| 13 | 57.424 | 0.045096 | -0.0069924 | -0.0021893 | 0.0011685 | -2.647E-04 | 3.7888E-05 | -3.7841E-06 |
| 14 | -0.80726 | -0.048855 | 0.0077149 | -0.001139 | 1.4717E-04 | -1.2012E-05 | 4.6461E-07 | 7.5632E-09 |
| 15 | -0.99056 | -0.063965 | 0.014619 | -0.0029549 | 4.6757E-04 | -5.5096E-05 | 4.7645E-06 | -3.0153E-07 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 3.0978E-06 | -1.0326E-07 | 0 |
| 3 | -6.4542E-06 | 2.5507E-07 | 0 |
| 4 | 4.4024E-06 | -1.8401E-07 | 0 |
| 5 | 2.1489E-05 | -1.0833E-06 | 0 |
| 6 | -3.8853E-06 | 1.4858E-07 | 0 |
| 7 | -6.4391E-07 | -1.7555E-09 | 0 |
| 8 | 1.8356E-06 | -6.6655E-08 | 0 |
| 9 | 3.5821E-07 | -7.6683E-09 | 0 |
| 10 | 1.5568E-05 | -3.522E-06 | 4.8629E-07 |
| 11 | -1.3514E-05 | 1.2972E-06 | -9.0101E-08 |
| 12 | -2.0235E-06 | 1.3871E-07 | -6.8321E-09 |
| 13 | 2.7507E-07 | -1.4789E-08 | 5.8548E-10 |
| 14 | -1.916E-09 | 1.1039E-10 | -3.6033E-12 |
| 15 | 1.3944E-08 | -4.6848E-10 | 1.1276E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.614 | mm | 0.0345 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.609 | mm | 0.0769 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -116.88 | mm | 0.935 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -40.524 | mm | 0.324 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 46.529 | mm | 0.372 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.544 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.019 | mm | 0.0642 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.815 | mm | 0.0545 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.76 deg | 8 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element2` (calculated -118.19), `f_element3` (calculated -41.0163): the
  printed focal length of this high-dispersion element fits about 550 nm (which the patent calls the
  d line); the table's indices are d-line values.
- **Doubtful values** `f_element5` (calculated -32.8225), `f_element6` (calculated 8.41988),
  `f_element7` (calculated -6.31332): the printed rows give this value (f=8.614, f1, f4 and TTL
  agree); Table 9's value does not follow from them.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
