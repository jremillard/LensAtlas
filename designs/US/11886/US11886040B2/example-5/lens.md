# Camera lens, 8 elements, 16 mm, f/1.02

- lens: US11886040B2/example-5
- source: US11886040B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.02
- half_field_deg: 29.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16 mm at f/1.02, with a half field of 29.95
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
- Half field: 29.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.58172 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 29.20447 | 17.3294 | air |  |
| 3 | 102.49622 | 3 | 1.72 / 50.2 | element 2 |
| 4 | 35.37128 | 26.618 | air |  |
| 5 | 684.22791 | 20 | 1.58313 / 59.4 | element 3 |
| 6 | -49.11435 | 0.5 | air |  |
| 7 | 45.57082 | 10 | 1.755 / 52.3 | element 4 |
| 8 | -411.05153 | 0 | air |  |
| 9 | infinity | 24.7768 | air | stop |
| 10 | -22.94586 | 3 | 1.95906 / 17.5 | element 5 |
| 11 | 71.12187 | 3 | air |  |
| 12 | 105.94925 | 10 | 1.801 / 35 | element 6 |
| 13 | -28.5241 | 0.1 | air |  |
| 14 | 47.06154 | 8 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -45.15446 | 1.71479 | air | asphere |
| 16 | -74.36116 | 2 | 1.95906 / 17.5 | element 8 |
| 17 | -148.96284 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.6065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 2.5120812E-05 | -9.6032632E-06 | 7.5164434E-08 | -9.4767507E-09 |
| 15 | 0 | 3.1649914E-05 | 2.5152374E-06 | -3.315044E-07 | 9.980692E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.98 | mm | 0.0719 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
