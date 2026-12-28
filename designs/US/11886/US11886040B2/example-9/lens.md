# Camera lens, 8 elements, 16.4 mm, f/0.95

- lens: US11886040B2/example-9
- source: US11886040B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.4
- f_number: 0.95
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.4 mm at f/0.95, with a half field of 29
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
- Half field: 29.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.48575 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 26.01465 | 6.27125 | air |  |
| 3 | 180.27847 | 3 | 1.72 / 50.2 | element 2 |
| 4 | 33.15156 | 29.99659 | air |  |
| 5 | 518.38382 | 20 | 1.58313 / 59.4 | element 3 |
| 6 | -45.30251 | 0.5 | air |  |
| 7 | 47.57602 | 10 | 1.755 / 52.3 | element 4 |
| 8 | 21014.60321 | 7 | air |  |
| 9 | infinity | 20.44833 | air | stop |
| 10 | -23.25585 | 3 | 2.1042 / 17 | element 5 |
| 11 | 89.54463 | 3 | air |  |
| 12 | 119.38402 | 10 | 1.801 / 35 | element 6 |
| 13 | -30.23344 | 0.1 | air |  |
| 14 | 48.37039 | 8 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -41.27182 | 1.71479 | air | asphere |
| 16 | -70.59538 | 2 | 2.1042 / 17 | element 8 |
| 17 | -78.06544 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 4.02156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 5.8835577E-06 | -9.9393326E-06 | 1.5002933E-07 | -8.4464704E-09 |
| 15 | 0 | -9.6259301E-06 | 5.0144763E-06 | -2.6483741E-07 | 5.3929464E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4 | mm | 0.0656 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.39 | mm | 0.0856 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
