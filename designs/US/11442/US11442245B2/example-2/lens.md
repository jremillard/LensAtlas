# Camera lens, 9 elements, 48.54 mm, f/3.55

- lens: US11442245B2/example-2
- source: US11442245B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.54
- f_number: 3.55
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 48.54 mm at f/3.55, with a half field of 30.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.547 | 1.01 | 1.6727 / 32.1 | element 1 |
| 2 | 15.881 | 3.18 | 1.83481 / 42.74 | element 2 |
| 3 | 73.497 | 4.16 | air |  |
| 4 | infinity | 5.69 | air | stop |
| 5 | -32.001 | 1.01 | 1.59551 / 39.24 | element 3 |
| 6 | 21.113 | 3.64 | 1.8919 / 37.13 | element 4 |
| 7 | -30.54 | 1.15 | air |  |
| 8 | -16.24 | 1.64 | 1.53172 / 48.84 | element 5 |
| 9 | 45.122 | 5.94 | 1.6516 / 58.55 | element 6 |
| 10 | -18.24 | 0.51 | air |  |
| 11 | -22.499 | 1.57 | 1.80625 / 40.91 | element 7, asphere |
| 12 | -24.003 | 4.74 | air | asphere |
| 13 | -24.421 | 3.34 | 1.85896 / 22.73 | element 8 |
| 14 | -122.438 | 5.95 | air |  |
| 15 | infinity | 3.94 | 1.90366 / 31.31 | element 9 |
| 16 | -80.306 | 19.63 | air |  |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.064985 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 6.7903826E-05 | -1.1185017E-05 | 1.0368349E-06 | 4.8207757E-08 | -4.7498433E-09 | -3.7734309E-10 | -1.7108671E-11 |
| 12 | 0 | 9.1740432E-05 | -1.4976327E-05 | 1.6963876E-06 | 1.1403876E-08 | -5.9322374E-09 | -3.7059522E-10 | 8.3667279E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | 2.0379508E-12 | 1.8912018E-13 | 5.3491724E-15 | -2.1765961E-16 | 1.0947969E-16 | -1.5644632E-17 | -3.1117477E-18 |
| 12 | 1.9843756E-12 | 2.1013188E-13 | 5.2973379E-15 | -8.8427059E-16 | -1.6450576E-16 | -5.0478708E-18 | 1.1876382E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | 3.7210495E-19 | -7.2827709E-21 | -1.82048E-22 |
| 12 | -1.0798695E-20 | 2.722753E-20 | -1.634538E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.54 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.57 | mm | 0.0903 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
