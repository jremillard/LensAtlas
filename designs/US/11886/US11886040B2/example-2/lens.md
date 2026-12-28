# Camera lens, 8 elements, 16.2 mm, f/1.06

- lens: US11886040B2/example-2
- source: US11886040B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.2
- f_number: 1.06
- half_field_deg: 29.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.2 mm at f/1.06, with a half field of 29.85
degrees.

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
- Half field: 29.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.9472 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 29.4669 | 10.27896 | air |  |
| 3 | 123.44667 | 3 | 1.497 / 81.5 | element 2 |
| 4 | 31.81477 | 34.64275 | air |  |
| 5 | 196.66333 | 16.162 | 1.58313 / 59.4 | element 3 |
| 6 | -49.56482 | 0.5 | air |  |
| 7 | 50.24087 | 7.12352 | 1.713 / 53.9 | element 4 |
| 8 | 896.72612 | 13.31721 | air |  |
| 9 | infinity | 15.33339 | air | stop |
| 10 | -21.54132 | 3 | 1.95906 / 17.5 | element 5 |
| 11 | 81.40668 | 3 | air |  |
| 12 | 172.11764 | 10 | 1.801 / 35 | element 6 |
| 13 | -26.16021 | 0.1 | air |  |
| 14 | 36.14047 | 8 | 1.8061 / 40.9 | element 7, asphere |
| 15 | -63.78049 | 1.71479 | air | asphere |
| 16 | -65.60343 | 2 | 1.95906 / 17.5 | element 8 |
| 17 | -194.83998 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.24704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | -1.7900418E-07 | -2.2606503E-06 | -9.639782E-08 | 1.1971687E-09 |
| 15 | 0 | 1.6944014E-06 | 3.0543843E-06 | -2.0263464E-07 | 6.9299864E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.2 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.62 | mm | 0.0745 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
