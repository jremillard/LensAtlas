# Miniature camera lens, 6 elements, 4.8 mm, f/2.05

- lens: US9323029B2/example-5
- source: US9323029B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.05
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is 4.8
mm at f/2.05, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16227 | air | stop |
| 2 | 2.56617 | 0.74504 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -279.59191 | 0.02999 | air | asphere |
| 4 | 5.55873 | 0.26261 | 1.6335 / 23.618 | element 2, asphere |
| 5 | 3.52032 | 0.56833 | air | asphere |
| 6 | 16.10776 | 0.44746 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 21.43481 | 0.30496 | air | asphere |
| 8 | 34.97635 | 0.55998 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -2.16409 | 0.09676 | air | asphere |
| 10 | -1.41595 | 0.48991 | 1.6335 / 23.618 | element 5, asphere |
| 11 | -1.73061 | 0.46965 | air | asphere |
| 12 | -1631.98652 | 1.01415 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.75954 | 0.5193 | air | asphere |
| 14 | infinity | 0.27263 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.30613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2754224 | -1.2294572E-02 | -9.4539101E-03 | 5.1644397E-02 | -1.1683125E-01 | -2.5150959E-02 | 9.2362298E-01 | -2.6152992E+00 |
| 3 | 7.679478 | -1.9570083E-01 | 1.024181E-01 | -7.7630965E-01 | 5.0147585E+00 | -1.0624451E+01 | 9.7710502E+00 | -1.4607089E+00 |
| 4 | -13.235111 | -2.5479186E-01 | 7.0783446E-02 | 4.8845556E-01 | -1.4039106E-01 | -5.0505518E-01 | 2.5537162E-01 | 9.9394917E-02 |
| 5 | -7.8514946 | -7.846091E-02 | 4.1556935E-02 | 1.0242472E-01 | -4.4967603E-02 | -1.5808509E-02 | -5.9336918E-02 | 3.1597619E-02 |
| 6 | -9.4261045 | -1.1010505E-01 | 1.1642019E-01 | 1.1459255E-01 | -1.1473752E+00 | 2.4731896E+00 | -1.8228165E+00 | -1.4398511E+00 |
| 7 | -4234.3104 | -1.4520054E-01 | 2.1913424E-01 | -2.1188298E-02 | -1.0819092E+00 | 2.398872E+00 | -2.6142888E+00 | 1.8798847E+00 |
| 8 | 99.00001 | -1.4302348E-01 | 1.1167432E-01 | 9.144973E-02 | -5.708622E-01 | 6.4976736E-01 | 4.3731319E-01 | -2.0138655E+00 |
| 9 | 0.4194715 | -1.7620857E-01 | 3.6531965E-01 | 6.2148123E-01 | -2.7286084E+00 | 4.1627223E+00 | -3.5480144E+00 | 9.9725736E-01 |
| 10 | -4.015761 | -1.1586213E-01 | 4.2856289E-01 | -7.1008505E-02 | -6.1281159E-01 | 4.9642618E-01 | -2.1072184E-01 | 1.6604027E-01 |
| 11 | -0.86920812 | 1.2485571E-01 | 6.342572E-02 | -9.662511E-02 | -4.1734724E-02 | 3.9379599E-02 | 1.1087594E-02 | -6.3489211E-03 |
| 12 | -11.138657 | -6.9500888E-02 | 1.6529908E-02 | 3.6719459E-03 | -6.7226849E-03 | 3.0701421E-03 | 1.2713804E-04 | 2.5342672E-04 |
| 13 | -5.6258698 | -5.9489704E-02 | 3.8750727E-02 | -1.0980977E-02 | 1.0589253E-03 | 1.9581248E-04 | -7.5622362E-05 | 1.442008E-05 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | 3.5867536E+00 | -2.6761328E+00 | 1.0405994E+00 | -1.6551494E-01 |
| 3 | -5.343394E+00 | 5.2397157E+00 | -2.1066471E+00 | 3.3019722E-01 |
| 4 | -1.8158621E-01 | 3.656425E-01 | -3.4046607E-01 | 1.0127367E-01 |
| 5 | 6.5597491E-02 | -6.4620925E-02 | 1.772895E-02 | -8.9350683E-04 |
| 6 | 3.9237412E+00 | -3.1876349E+00 | 1.1938789E+00 | -1.7425119E-01 |
| 7 | -1.2241707E+00 | 7.5873709E-01 | -3.0910516E-01 | 5.2776778E-02 |
| 8 | 2.4333609E+00 | -1.4978792E+00 | 4.766064E-01 | -6.2457827E-02 |
| 9 | 1.2765217E+00 | -1.466161E+00 | 5.9025391E-01 | -8.6410299E-02 |
| 10 | 4.01587E-03 | -1.3663197E-01 | 8.1663948E-02 | -1.4548198E-02 |
| 11 | -4.1325414E-03 | 2.4384492E-03 | -3.3945016E-04 | 6.6486053E-06 |
| 12 | -3.5168597E-04 | 7.8564959E-05 | 3.7983635E-07 | -9.353431E-07 |
| 13 | -7.2336515E-06 | 2.4666383E-06 | -3.4021114E-07 | 1.114317E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.01 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
