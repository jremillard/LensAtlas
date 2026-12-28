# Miniature camera lens, 6 elements, 4.07 mm, f/2.6

- lens: US8385006B2/embodiment-1
- source: US8385006B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 2.6
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.07 mm at f/2.6, with a
half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68817 | 0.566 | 1.544 / 55.9 | element 1, asphere |
| 2 | -54.4366 | -0.026 | air | asphere |
| 3 | infinity | 0.187 | air | stop |
| 4 | -3.3598 | 0.261 | 1.632 / 23.4 | element 2, asphere |
| 5 | -40.4367 | 0.113 | air | asphere |
| 6 | 2.27747 | 0.266 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.325 | 0.619 | air | asphere |
| 8 | -1.67621 | 0.491 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.33483 | 0.057 | air | asphere |
| 10 | 2.82225 | 0.338 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.87605 | 0.375 | air | asphere |
| 12 | 1.30053 | 0.464 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.09292 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.994728 | 1.59061E-03 | 1.09469E-02 | -1.46547E-01 | 3.00673E-01 | -5.23152E-01 | 4.09767E-01 | -1.59312E-01 |
| 2 | -1 | -7.66451E-02 | -7.01206E-02 | -5.69562E-02 | 6.34619E-01 | -1.07352E+00 | -3.41685E-01 | 1.15796E+00 |
| 4 | -10 | 9.27752E-02 | -3.41956E-02 | 1.13669E-01 | -3.41332E-01 | 2.19885E-01 | 2.09379E-01 | -1.66569E-01 |
| 5 | -1 | 1.87048E-01 | -3.04114E-02 | 2.87264E-02 | -1.58393E-02 | -1.04721E-01 | 1.36113E-01 | -1.46176E-02 |
| 6 | -1 | -5.38455E-02 | -3.44462E-02 | -2.14017E-02 | 3.57584E-03 | 0 | 0 | 0 |
| 7 | -1 | -2.83211E-02 | -3.33608E-02 | -1.31147E-02 | 2.65328E-03 | 0 | 0 | 0 |
| 8 | -3.61596 | -1.06439E-01 | 5.81821E-02 | -1.07226E-01 | 9.1527E-02 | -1.17124E-03 | -1.57509E-02 | -4.87416E-03 |
| 9 | -1.2141 | -4.12421E-02 | 2.56195E-02 | -3.19532E-02 | 1.11242E-02 | 8.02637E-03 | 2.57108E-03 | -2.59621E-03 |
| 10 | -5.67803 | -2.86288E-02 | 7.40712E-03 | -3.90295E-03 | 1.00887E-03 | 2.13454E-05 | -4.88672E-05 | 4.7449E-06 |
| 11 | -10 | -1.52934E-04 | -7.81982E-03 | 5.54585E-04 | 2.1352E-04 | -6.99915E-07 | -1.21257E-05 | 1.09951E-06 |
| 12 | -7.59004 | -6.31902E-02 | 7.22119E-03 | -1.85957E-04 | 0 | 0 | 0 | 0 |
| 13 | -5.68534 | -4.25796E-02 | 2.01384E-03 | -5.15087E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.81 | mm | 0.0465 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 68.88 | mm | 0.551 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.25 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.05 | mm | 0.0964 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -57.2 | mm | 0.458 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
