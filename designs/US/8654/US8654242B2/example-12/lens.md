# Miniature camera lens, 4 elements, 3.962 mm, f/2.8

- lens: US8654242B2/example-12
- source: US8654242B2
- example: Numerical Example 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.962
- f_number: 2.8
- half_field_deg: 36.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.962 mm at f/2.8, with a half field of 36.58 degrees.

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
- Half field: 36.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.898 | 0.773 | 1.497 / 81.61 | element 1, asphere |
| 3 | -2.524 | 0.636 | air | asphere |
| 4 | -1.163 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | -1.733 | 0.516 | air | asphere |
| 6 | 14.168 | 1.081 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.129 | 0.4 | air | asphere |
| 8 | 5.902 | 0.45 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 1.161 | 0.594 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.728 | -5.8462E-02 | -9.8713E-03 | -1.426E-01 | 2.3855E-01 | -2.4086E-01 | 8.4941E-02 | 0 |
| 3 | 3.8463 | -5.3699E-02 | 2.9418E-02 | -7.9605E-02 | 1.585E-01 | -1.4738E-01 | 5.6192E-02 | 0 |
| 4 | -3.3413 | -1.2915E-01 | 3.9888E-01 | -3.6717E-01 | 2.1473E-01 | -7.4718E-02 | 1.2071E-02 | 0 |
| 5 | -17.023 | -3.268E-01 | 9.3412E-01 | -1.4471E+00 | 1.6513E+00 | -1.286E+00 | 6.2272E-01 | -1.6332E-01 |
| 6 | 6.9766 | -5.8809E-02 | 5.4584E-02 | -5.1044E-02 | 2.2469E-02 | -5.4223E-03 | 5.3021E-04 | 0 |
| 7 | 0 | 1.0747E-02 | -2.0621E-03 | -2.8274E-03 | 1.2984E-03 | -4.6925E-04 | 1.0462E-04 | 0 |
| 8 | -196.1 | -1.8946E-01 | 5.1005E-02 | -6.6501E-03 | -1.5519E-03 | 1.0531E-03 | -1.6313E-04 | 0 |
| 9 | -4.7431 | -8.8521E-02 | 3.2516E-02 | -8.8001E-03 | 1.491E-03 | -1.4098E-04 | 5.4495E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.962 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.041 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.58 deg | 2.98 | mm | 0.0596 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
