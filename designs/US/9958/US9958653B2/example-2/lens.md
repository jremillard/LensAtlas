# Wide-angle lens, 14 elements, 12.22 mm, f/1.28

- lens: US9958653B2/example-2
- source: US9958653B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.22
- f_number: 1.28
- half_field_deg: 46.16
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.22
mm at f/1.28, with a half field of 46.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.044 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 20.661 | 2.17 | air |  |
| 3 | 23.93 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 16.138 | 5.37 | air |  |
| 5 | 21.611 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 11.913 | 2.85 | air | asphere |
| 7 | 24.962 | 3.44 | 2.001 / 29.13 | element 4 |
| 8 | 53.374 | 0.4 | air |  |
| 9 | 34.784 | 5.15 | 2.001 / 29.13 | element 5 |
| 10 | -53.257 | 1 | 1.54814 / 45.79 | element 6 |
| 11 | 14.97 | 11.39 | air |  |
| 12 | -28.403 | 1.2 | 1.85478 / 24.8 | element 7 |
| 13 | 20.951 | 6.03 | 1.72 / 43.69 | element 8 |
| 14 | -33.655 | 0.8 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 49.077 | 5.33 | 1.91082 / 35.25 | element 9 |
| 17 | -31.682 | 0.4 | air |  |
| 18 | 45.282 | 6.08 | 1.497 / 81.61 | element 10 |
| 19 | -19.966 | 1.2 | 2.001 / 29.13 | element 11 |
| 20 | -55.421 | 2.4 | air |  |
| 21 | -342.302 | 1.2 | 1.7432 / 49.34 | element 12, asphere |
| 22 | 41.214 | 7.06 | air | asphere |
| 23 | 47.308 | 5.7 | 1.6935 / 53.21 | element 13, asphere |
| 24 | -19.021 | 0.4 | air | asphere |
| 25 | -62.081 | 2 | 1.8 / 29.84 | element 14 |
| 26 | -1714.984 | 11.27 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -3.99414E-05 | -5.18429E-08 | 6.69658E-14 |
| 6 | -0.577 | -4.36841E-05 | -1.9553E-07 | 3.83789E-11 |
| 21 | 0 | 6.67877E-05 | -1.58982E-07 | 4.64529E-10 |
| 22 | 0 | 7.70376E-05 | -5.50923E-08 | 5.33851E-10 |
| 23 | 0 | -1.24954E-05 | 8.81283E-08 | 9.00353E-12 |
| 24 | 0 | 4.48788E-05 | -4.0073E-08 | 3.07057E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.155 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
