# Wide-angle lens, 17 elements, 10 mm, f/1.91

- lens: US9664884B2/example-6
- source: US9664884B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.91
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.91,
with a half field of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.127 | 6.87 | 1.51007 / 56.24 | element 1, asphere |
| 2 | -357.511 | 0.31 | air | asphere |
| 3 | 99.068 | 5.73 | 1.51007 / 56.24 | element 2, asphere |
| 4 | 104.918 | 15.51 | air | asphere |
| 5 | 766.372 | 2.6 | 1.8061 / 40.92 | element 3 |
| 6 | 28.813 | 23.96 | air |  |
| 7 | -89.074 | 3.24 | 1.61104 / 60.73 | element 4 |
| 8 | 103.24 | 7.81 | air |  |
| 9 | -153.133 | 2.61 | 1.58698 / 61.65 | element 5 |
| 10 | 54.213 | 9.88 | 1.51742 / 52.43 | element 6 |
| 11 | -114.963 | 16.57 | air |  |
| 12 | 89.69 | 8.33 | 1.804 / 46.58 | element 7 |
| 13 | -111.322 | 16 | air |  |
| 14 | 86.888 | 5.52 | 1.5927 / 35.31 | element 8 |
| 15 | -3116.03 | 1.99 | air |  |
| 16 | -76.741 | 1.61 | 1.73041 / 43.91 | element 9 |
| 17 | -627.376 | 23.28 | air |  |
| 18 | 47.832 | 4.69 | 1.497 / 81.54 | element 10 |
| 19 | -1155.823 | 10.81 | air |  |
| 20 | 62.617 | 1.91 | 1.80139 / 45.45 | element 11, asphere |
| 21 | 25.55 | 1.56 | air | asphere |
| 22 | 40.245 | 11.54 | 1.497 / 81.54 | element 12 |
| 23 | -15.615 | 2.08 | 1.804 / 46.58 | element 13 |
| 24 | -79.778 | 1.09 | air |  |
| 25 | -89.371 | 2.61 | 1.8061 / 40.92 | element 14 |
| 26 | 43.611 | 6.25 | 1.497 / 81.54 | element 15 |
| 27 | -55.149 | 0.31 | air |  |
| 28 | 104.013 | 8.33 | 1.497 / 81.54 | element 16 |
| 29 | -32.424 | 0.31 | air |  |
| 30 | 99.672 | 6.25 | 1.58596 / 61.6 | element 17 |
| 31 | -76.968 | 10.56 | air |  |
| 32 | infinity | 36.44 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.010245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.7748532 | -1.8322705E-17 | 1.2059863E-05 | 2.1518286E-06 | -2.4333625E-07 | 1.086145E-08 | -2.6144817E-10 | 3.2671597E-12 |
| 2 | 39.030222 | -2.3783935E-18 | 2.7300228E-05 | 8.4659426E-07 | -9.7425393E-08 | 9.3444082E-10 | 4.533866E-11 | 1.5992718E-13 |
| 3 | 0.5783416 | 8.5949596E-20 | 2.5877695E-05 | 4.7591191E-07 | -1.4140458E-07 | 1.7761274E-09 | 2.1069254E-10 | -4.5170392E-12 |
| 4 | -12.296999 | 0 | 2.2321497E-05 | 9.7779369E-07 | -1.802766E-07 | -5.1867668E-10 | 5.5880453E-10 | -7.0572641E-12 |
| 20 | 0 | 0 | -2.6335122E-06 | 0 | -4.9925079E-09 | 0 | 1.5935044E-10 | 0 |
| 21 | 0 | 0 | -5.841387E-06 | 0 | -2.1134619E-08 | 0 | 1.4452544E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.3090866E-15 | -7.1507172E-16 | 1.5824141E-17 | -1.7059592E-19 | 6.0812988E-22 | 4.2875601E-24 | -2.5885907E-26 |
| 2 | -4.6594435E-14 | 3.5341163E-16 | 1.3835312E-17 | -1.5156299E-19 | -2.1620143E-21 | 2.7788901E-23 | 1.4033469E-25 |
| 3 | -1.6224247E-13 | 4.6362705E-15 | 7.0115155E-17 | -2.4931395E-18 | -1.6115119E-20 | 6.8726588E-22 | 1.5383995E-24 |
| 4 | -8.161968E-13 | 1.6607995E-14 | 6.2073444E-16 | -1.5200462E-17 | -2.38793E-19 | 6.3379461E-21 | 3.6746064E-23 |
| 20 | -3.1729954E-14 | 0 | -6.3356523E-16 | 0 | 3.5500866E-20 | 0 | 5.608016E-25 |
| 21 | 2.6825997E-14 | 0 | -9.0526529E-16 | 0 | -1.554695E-18 | 0 | 3.853493E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | -7.5847582E-29 | 0 |
| 2 | -1.968867E-27 | 0 |
| 3 | -7.626409E-26 | 0 |
| 4 | -1.0036214E-24 | 0 |
| 20 | 0 | 2.1603571E-30 |
| 21 | 0 | -5.8626518E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
