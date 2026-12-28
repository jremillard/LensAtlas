# Zoom lens, 10 elements, 4.11 to 19.37 mm, f/2.48 to 6.03

- lens: US9429767B2/table-41
- source: US9429767B2
- example: Table 41, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 19.37
- f_number: 2.48 to 6.03
- half_field_deg: 37.17 to 8.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 10 elements and 10
aspheric surfaces. The focal length is 4.11 to 19.37 mm at f/2.48 to 6.03, with a half field of
37.17 to 8.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 2.48 | 37.17 | 13.5 | 2.067 | 1.559 | 0.368229 |
| 2 | 8.96 | 4.06 | 19.21 | 6.823 | 1.768 | 8.535 | 0.36565 |
| 3 | 19.37 | 6.03 | 8.78 | 0.5 | 8.758 | 7.868 | 0.371854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.816 | 0.4 | 1.7725 / 49.5 | element 1, asphere |
| 2 | 6.329 | 1.4 | air | asphere |
| 3 | infinity | 4 | 1.91082 / 35.3 |  |
| 4 | infinity | 0.489 | air |  |
| 5 | -9.525 | 1.006 | 1.94594 / 18 | element 2 |
| 6 | -6.754 | 0.292 | air |  |
| 7 | -5.263 | 0.6 | 1.7725 / 49.5 | element 3, asphere |
| 8 | -10.151 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.454 | 1.929 | 1.61881 / 63.9 | element 4, asphere |
| 11 | -13.804 | 0.442 | air | asphere |
| 12 | 19.601 | 1.399 | 1.497 / 81.6 | element 5 |
| 13 | -15.449 | 0.818 | 1.91082 / 35.3 | element 6 |
| 14 | 4.652 | 0.385 | air |  |
| 15 | 5.91 | 1.548 | 1.59349 / 67 | element 7 |
| 16 | -10.691 | d16 | air |  |
| 17 | -16.746 | 0.877 | 1.78472 / 25.7 | element 8 |
| 18 | -6.667 | 0.414 | air |  |
| 19 | -7.634 | 0.5 | 1.8208 / 42.7 | element 9, asphere |
| 20 | 17.66 | d20 | air | asphere |
| 21 | -22.875 | 1.395 | 1.54358 / 55.7 | element 10, asphere |
| 22 | -7.437 | 0.2 | air | asphere |
| 23 | infinity | 4 | 1.91082 / 35.3 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -7.61269E-04 | 3.89686E-05 | -5.50013E-07 |
| 2 | -0.8638 | -5.45865E-04 | 4.18523E-05 | 6.25047E-07 |
| 7 | 0 | 8.93254E-04 | -1.03024E-05 | 0 |
| 8 | 0 | 5.28302E-04 | -2.27196E-05 | 0 |
| 10 | -1.1952 | 3.85536E-04 | 6.58467E-06 | 2.33672E-07 |
| 11 | 0 | 7.04323E-04 | -3.18758E-06 | 0 |
| 19 | 0 | -1.62345E-03 | 6.39719E-05 | 0 |
| 20 | 0 | -1.1442E-03 | 7.65647E-05 | 0 |
| 21 | 0 | 7.65337E-04 | -1.84305E-04 | -7.37579E-06 |
| 22 | 0 | 2.82047E-03 | -3.20098E-04 | 1.46908E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00041 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.17 deg, position 1 | 2.56 | mm | 0.0512 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | TABLE-US-00041 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00041 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.21 deg, position 2 | 3.08 | mm | 0.0616 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 19.37 | mm | 0.0775 | printed | TABLE-US-00041 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.00969 | printed | TABLE-US-00041 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.78 deg, position 3 | 3.08 | mm | 0.0616 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
