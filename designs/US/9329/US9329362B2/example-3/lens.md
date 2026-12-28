# Camera lens, 11 elements, 23.77 mm, f/1.45

- lens: US9329362B2/example-3
- source: US9329362B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.77
- f_number: 1.45
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 23.77 mm at f/1.45, with a half field of
30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.84 | 1.42 | 1.51742 / 52.4 | element 1 |
| 2 | 20.912 | 6.55 | air |  |
| 3 | 833.382 | 1.3 | 1.5927 / 35.3 | element 2 |
| 4 | 86.332 | 8.69 | air |  |
| 5 | 32.599 | 3.59 | 2.00069 / 25.5 | element 3 |
| 6 | 1515.986 | 0.15 | air |  |
| 7 | 25.975 | 5.28 | 1.883 / 40.8 | element 4 |
| 8 | -53.99 | 2.47 | 1.8081 / 22.8 | element 5 |
| 9 | 16.687 | 0.22 | air |  |
| 10 | 17.859 | 2.15 | 1.713 / 53.9 | element 6 |
| 11 | 25.594 | 3.19 | air |  |
| 12 | infinity | 7 | air | stop |
| 13 | -9.523 | 1.38 | 1.8061 / 40.7 | element 7, asphere |
| 14 | -13.158 | 0.15 | air | asphere |
| 15 | 133.058 | 5.58 | 1.883 / 40.8 | element 8 |
| 16 | -13.512 | 1.22 | 1.75211 / 25.1 | element 9 |
| 17 | -206.935 | 4.32 | 1.883 / 40.8 | element 10 |
| 18 | -21.298 | 0.9 | air |  |
| 19 | -40.269 | 1.2 | 1.51742 / 52.4 | element 11 |
| 20 | -268.832 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.032219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -0.891576 | 2.2484116E-04 | 2.53366E-05 | 2.1774318E-04 | -1.0404907E-04 | 3.0501999E-05 | -4.6541104E-06 | -1.2296253E-07 |
| 14 | -0.9211877 | 7.952972E-05 | 5.1055668E-04 | -4.288721E-04 | 3.7956223E-04 | -1.7049288E-04 | 3.5448024E-05 | 1.1537504E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 2.2245649E-07 | -4.4198888E-08 | 2.0652285E-09 | 6.0580937E-10 | -1.1140225E-10 | 5.798845E-12 | 2.8469167E-13 |
| 14 | -2.3009846E-06 | 4.2366052E-07 | 6.9515088E-09 | -1.2405806E-08 | 1.3339079E-09 | 7.2519906E-11 | -2.417434E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | -5.911781E-14 | 5.0535535E-15 | -3.2461844E-16 | 1.0459292E-17 |
| 14 | 1.2073702E-12 | 8.9801447E-14 | -1.1416432E-14 | 3.3888041E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.77 | mm | 0.0951 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.88 | mm | 0.0595 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
