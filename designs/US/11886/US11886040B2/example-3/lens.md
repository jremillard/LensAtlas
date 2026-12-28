# Camera lens, 8 elements, 16.4 mm, f/1.12

- lens: US11886040B2/example-3
- source: US11886040B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.4
- f_number: 1.12
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.4 mm at f/1.12, with a half field of 29.2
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
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.52939 | 2 | 1.73779 / 54.22 | element 1 |
| 2 | 27.26458 | 16.13348 | air |  |
| 3 | 105.84028 | 3 | 1.63163 / 34.88 | element 2 |
| 4 | 33.26965 | 27.2101 | air |  |
| 5 | -428.92544 | 20 | 1.58313 / 59.37 | element 3 |
| 6 | -48.03573 | 0.5 | air |  |
| 7 | 44.10977 | 10 | 1.755 / 52.32 | element 4 |
| 8 | -318.91376 | -0.30786 | air |  |
| 9 | infinity | 24.97128 | air | stop |
| 10 | -21.89029 | 3 | 1.95906 / 17.47 | element 5 |
| 11 | 63.31814 | 3 | air |  |
| 12 | 107.30665 | 10 | 1.801 / 34.97 | element 6 |
| 13 | -28.19416 | 0.1 | air |  |
| 14 | 47.12377 | 8 | 1.8061 / 40.93 | element 7, asphere |
| 15 | -45.81782 | 1.71479 | air | asphere |
| 16 | -80.05048 | 2 | 1.95906 / 17.47 | element 8 |
| 17 | -453.12967 | 14 | air |  |
| 18 | infinity | 3.61667 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.80313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 2.1745943E-05 | -7.3733307E-06 | 4.8455074E-08 | -9.431111E-09 |
| 15 | 0 | 3.052088E-05 | 1.6987087E-06 | -2.5205726E-07 | 6.4695736E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4 | mm | 0.0656 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.18 | mm | 0.0727 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
