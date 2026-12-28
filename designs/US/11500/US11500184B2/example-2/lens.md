# Camera lens, 11 elements, 34.989 mm, f/1.45

- lens: US11500184B2/example-2
- source: US11500184B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.989
- f_number: 1.45
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 34.989 mm at f/1.45, with a half field of
22.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.5 | 1.48749 / 70.24 | element 1 |
| 2 | 28.63 | 16.1 | air |  |
| 3 | 25.51 | 5.53 | 1.883 / 40.8 | element 2 |
| 4 | 452.6 | 0.2 | air |  |
| 5 | 33.81 | 5.58 | 1.497 / 81.61 | element 3 |
| 6 | -56.92 | 1.35 | 1.69895 / 30.13 | element 4 |
| 7 | 13.94 | 0.37 | air |  |
| 8 | 14.99 | 2.92 | 1.91082 / 35.25 | element 5 |
| 9 | 23.8 | 3.42 | air |  |
| 10 | infinity | 8.17 | air | stop |
| 11 | -12.53 | 1.3 | 1.51633 / 64.06 | element 6, asphere |
| 12 | -20.85 | 0.2 | air | asphere |
| 13 | -50.14 | 4.51 | 1.497 / 81.61 | element 7 |
| 14 | -11.13 | 1.3 | 1.59551 / 39.24 | element 8 |
| 15 | -24.85 | 0.2 | air |  |
| 16 | 96.7 | 1.3 | 1.85896 / 22.73 | element 9 |
| 17 | 31.98 | 6.33 | 1.883 / 40.76 | element 10 |
| 18 | -25.58 | 4.57 | air |  |
| 19 | -34.58 | 1.35 | 1.48749 / 70.24 | element 11 |
| 20 | 83.33 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 11 | -0.9 | -5.25501E-04 | 9.502263E-04 | -4.7739023E-04 | 9.4362708E-05 | 2.5590244E-05 | -1.5113692E-05 | 1.9361473E-06 |
| 12 | -0.9 | -2.9084148E-04 | 6.8918858E-04 | -4.0476077E-04 | 2.217865E-04 | -7.1826126E-05 | 7.0734762E-06 | 4.9660214E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 11 | 1.1497364E-07 | -8.4504542E-09 | -1.31569E-08 | 2.6124503E-09 | -2.6930153E-10 | 5.2623568E-11 | -9.3872515E-12 |
| 12 | -2.7827653E-06 | 7.6816219E-07 | -1.4786756E-07 | 2.4223614E-08 | -3.7505651E-09 | 5.0165999E-10 | -4.9244131E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 11 | 6.1024759E-13 | 2.6516786E-14 | -5.1069737E-15 | 1.7710155E-16 |
| 12 | 3.077224E-12 | -9.9066089E-14 | 4.5997054E-16 | 4.0855602E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.989 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.915 | mm | 0.0517 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
