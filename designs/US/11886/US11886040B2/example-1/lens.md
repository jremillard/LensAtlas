# Camera lens, 8 elements, 16.4 mm, f/0.97

- lens: US11886040B2/example-1
- source: US11886040B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.4
- f_number: 0.97
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.4 mm at f/0.97, with a half field of 29.1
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
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.53351 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 25.97218 | 6.4894 | air |  |
| 3 | 582.21683 | 3 | 1.72 / 50.2 | element 2 |
| 4 | 41.34847 | 26.89825 | air |  |
| 5 | 210.53601 | 20 | 1.58313 / 59.4 | element 3 |
| 6 | -48.5836 | 0.5 | air |  |
| 7 | 48.98875 | 10 | 1.755 / 52.3 | element 4 |
| 8 | -3167.61343 | 5 | air |  |
| 9 | infinity | 22.63881 | air | stop |
| 10 | -22.30331 | 3 | 1.95906 / 17.5 | element 5 |
| 11 | 73.88613 | 3 | air |  |
| 12 | 98.52309 | 10 | 1.801 / 35 | element 6 |
| 13 | -30.25892 | 0.1 | air |  |
| 14 | 43.48329 | 8 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -42.51341 | 1.71479 | air | asphere |
| 16 | -65.69558 | 2 | 1.95906 / 17.5 | element 8 |
| 17 | -90.68973 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 2.50831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 9.0694535E-06 | -8.9190205E-06 | 1.3947544E-07 | -7.8986724E-09 |
| 15 | 0 | 1.5152694E-06 | 5.0008283E-06 | -2.245941E-07 | 6.3532621E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.88 | mm | 0.0795 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
