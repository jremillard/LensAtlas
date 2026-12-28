# Camera lens, 11 elements, 23.71 mm, f/1.45

- lens: US9329362B2/example-1
- source: US9329362B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.71
- f_number: 1.45
- half_field_deg: 30.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 23.71 mm at f/1.45, with a half field of
30.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.18 | 1.5 | 1.92286 / 20.9 | element 1 |
| 2 | 23.57 | 15.2 | air |  |
| 3 | 45.21 | 3.55 | 1.883 / 40.8 | element 2 |
| 4 | -120.4 | 0.3 | air |  |
| 5 | 21.6 | 4.15 | 1.883 / 40.8 | element 3 |
| 6 | 131 | 1.21 | 1.48749 / 70.2 | element 4 |
| 7 | 16.45 | 2.24 | air |  |
| 8 | 50.14 | 1.4 | 1.58313 / 59.5 | element 5, asphere |
| 9 | 27.77 | 3.49 | air | asphere |
| 10 | infinity | 7.16 | air | stop |
| 11 | -9.043 | 1.3 | 1.8061 / 40.7 | element 6, asphere |
| 12 | -11.72 | 0.15 | air | asphere |
| 13 | 186.9 | 5.22 | 1.883 / 40.8 | element 7 |
| 14 | -13.53 | 1.22 | 1.8081 / 22.8 | element 8 |
| 15 | 88.27 | 5.21 | 1.883 / 40.8 | element 9 |
| 16 | -21.82 | 1 | air |  |
| 17 | 665.4 | 3.15 | 1.497 / 81.6 | element 10 |
| 18 | -37.66 | 1.21 | 1.6727 / 32.1 | element 11 |
| 19 | 124.9 | 10 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.542187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 8.8657152E-05 | -6.9461047E-05 | -1.6846379E-06 | 3.4045787E-06 | 2.4802865E-06 | -1.8470155E-06 | 3.8669115E-07 |
| 9 | -1 | -1.7964702E-04 | 2.1184487E-04 | -2.0128175E-04 | 9.1493026E-05 | -1.8876341E-05 | -7.5690311E-07 | 1.201507E-06 |
| 11 | -1 | 3.3011939E-04 | 4.0248958E-06 | 3.5023244E-05 | 5.8298688E-05 | -2.8949301E-05 | 5.6302173E-07 | 3.0292236E-06 |
| 12 | -1 | 5.7030623E-04 | -1.7378335E-04 | 1.4004636E-04 | 3.7630099E-05 | -3.9903923E-05 | 1.0044095E-05 | 2.5474873E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 9.3593405E-09 | -1.5785841E-08 | 1.8266379E-09 | 1.3548276E-10 | -4.1663721E-11 | 1.4705013E-12 | 2.9651895E-13 |
| 9 | -1.8089335E-07 | -1.4496566E-08 | 6.3911776E-09 | -2.8942203E-10 | -8.362015E-11 | 9.2415725E-12 | 3.2554144E-13 |
| 11 | -7.2911416E-07 | -3.4146252E-08 | 3.4124384E-08 | -2.9036243E-09 | -5.1469176E-10 | 9.1574265E-11 | 8.7369816E-13 |
| 12 | -5.9452307E-07 | 9.1716911E-08 | 5.6348979E-09 | -2.9943568E-09 | 2.1484568E-10 | 2.5777228E-11 | -4.8269646E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | -2.6470811E-14 | -2.6711679E-16 | 1.0417649E-16 | -3.2262424E-18 |
| 9 | -8.5018383E-14 | 1.5598631E-15 | 2.7388814E-16 | -1.1804992E-17 |
| 11 | -9.4537976E-13 | 3.5863177E-14 | 3.1382126E-15 | -1.8835785E-16 |
| 12 | 1.3921545E-13 | 2.274029E-14 | -2.0876011E-15 | 5.3965007E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.71 | mm | 0.0948 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.39 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
