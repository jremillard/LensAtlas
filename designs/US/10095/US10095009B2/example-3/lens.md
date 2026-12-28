# Camera lens, 14 elements, 56.68 mm, f/3.56

- lens: US10095009B2/example-3
- source: US10095009B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 3.56
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 2 aspheric surfaces. The focal length is 56.68 mm at f/3.56, with a half field of 13.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.487 | 4.3 | 1.6779 / 55.34 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 101.8798 | 1.71 | 1.60342 / 38.03 | element 2 |
| 4 | 37.9358 | 7.1 | 1.497 / 81.54 | element 3 |
| 5 | 421.026 | 13.131 | air |  |
| 6 | -232.265 | 0.849 | 1.8061 / 40.92 | element 4 |
| 7 | 18.5288 | 2.481 | 1.92286 / 20.88 | element 5 |
| 8 | 41.9092 | 2.159 | air |  |
| 9 | -43.0062 | 0.8 | 1.883 / 40.76 | element 6 |
| 10 | -2082.9947 | 16.697 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 32.9318 | 3.2 | 1.72777 / 40.33 | element 7, asphere |
| 13 | 156.9787 | 6.554 | air | asphere |
| 14 | 72.9948 | 5.75 | 1.43875 / 94.93 | element 8 |
| 15 | -22.9991 | 0.3 | air |  |
| 16 | 39.5181 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 20.3004 | 6.364 | air |  |
| 18 | 28.9403 | 3.91 | 1.757 / 47.82 | element 10 |
| 19 | -40.7118 | 0.85 | 1.801 / 34.97 | element 11 |
| 20 | 115.5822 | 14.463 | air |  |
| 21 | infinity | 2.353 | 1.92286 / 18.9 | element 12 |
| 22 | -69.0045 | 1.5 | 1.6968 / 55.53 | element 13 |
| 23 | 26.9603 | 6.922 | air |  |
| 24 | infinity | 3.939 | 1.48749 / 70.23 | element 14 |
| 25 | -58.4259 | 18.925 | air |  |
| 26 | infinity | 0.59 | 1.54763 / 54.98 |  |
| 27 | infinity | 0.81 | air |  |
| 28 | infinity | 1.45 | 1.54763 / 54.98 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 31 | infinity | 1.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.5647933E-05 | 5.78924E-06 | -3.5709865E-06 | 4.1487145E-07 | -1.911096E-08 | -1.2738937E-09 | 9.4466994E-11 |
| 13 | 0 | -1.8421397E-06 | 1.6258537E-05 | 5.1130288E-07 | -3.2584405E-07 | 4.2201496E-08 | -4.0993561E-10 | -3.4699955E-10 |

| surface | A10 |
|---|---|
| 12 | -5.7099924E-12 |
| 13 | 1.4095854E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
