# Camera lens, 18 elements, 90.69 mm, f/1.44

- lens: US11061207B2/example-4
- source: US11061207B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.69
- f_number: 1.44
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 90.69 mm at f/1.44, with a half field of
16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.3198 | 6.31 | 2.00272 / 19.32 | element 1 |
| 2 | 296.9315 | 0.15 | air |  |
| 3 | 56.9835 | 5 | 1.497 / 81.54 | element 2 |
| 4 | 81.6191 | 3 | air |  |
| 5 | 120.5885 | 2 | 1.6398 / 34.47 | element 3 |
| 6 | 47.0088 | 7.3 | air |  |
| 7 | 241.5805 | 4.85 | 1.8707 / 40.73 | element 4 |
| 8 | -167.9267 | 1.7 | 1.89286 / 20.36 | element 5 |
| 9 | 81.3917 | 1.01 | air |  |
| 10 | 92.232 | 3.8 | 1.90366 / 31.31 | element 6 |
| 11 | 221.0199 | 4 | air |  |
| 12 | infinity | 19.52 | air | stop |
| 13 | 60.5274 | 4.63 | 2.00272 / 19.32 | element 7 |
| 14 | 146.5635 | 0.15 | air |  |
| 15 | 75.2797 | 7.92 | 1.497 / 81.54 | element 8 |
| 16 | -121.1586 | 1.5 | 1.74077 / 27.79 | element 9 |
| 17 | 48.2221 | 11.89 | air |  |
| 18 | -36.3175 | 2.16 | 1.80809 / 22.76 | element 10 |
| 19 | 144.4083 | 11.48 | 1.65844 / 50.88 | element 11 |
| 20 | -59.1899 | 0.15 | air |  |
| 21 | -245.0172 | 5.17 | 1.95906 / 17.47 | element 12 |
| 22 | -72.4984 | 0.15 | air |  |
| 23 | 115.0585 | 9.67 | 1.497 / 81.54 | element 13 |
| 24 | -91.4347 | 1.75 | air |  |
| 25 | 76.0704 | 8.34 | 1.816 / 46.62 | element 14 |
| 26 | -389.839 | 0.1 | air |  |
| 27 | 726.2021 | 1.76 | 1.673 / 38.26 | element 15 |
| 28 | 70.1373 | 3.37 | 2.001 / 29.13 | element 16 |
| 29 | 119.4884 | 0.74 | air |  |
| 30 | 112.5814 | 1.67 | 1.72047 / 34.71 | element 17 |
| 31 | 46.1672 | 6.76 | air |  |
| 32 | 184.695 | 2 | 1.80139 / 45.45 | element 18, asphere |
| 33 | 87.2134 | 33.37 | air | asphere |
| 34 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 32 | 0 | -2.8542387E-06 | 1.1438446E-08 | -7.897815E-10 | 3.6695345E-12 | 4.5431667E-13 | 4.7979237E-15 | -2.3827989E-16 |
| 33 | 0 | -4.4946748E-07 | -4.1638264E-08 | 2.0418984E-09 | 7.2150774E-12 | -7.7607811E-13 | -1.4904222E-14 | 2.4260238E-16 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 32 | -1.0951538E-17 | -1.0260798E-19 | 1.0991713E-20 | 7.3915527E-22 | 2.4943114E-23 | 3.208652E-25 | -2.0337501E-26 |
| 33 | 2.22352E-17 | 6.9325533E-19 | 8.4576603E-21 | -2.626181E-22 | -1.6291929E-23 | -2.32114E-25 | 1.8028026E-26 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 32 | -1.6773109E-27 | -5.4383756E-29 | 1.2680289E-30 |
| 33 | 1.3318048E-27 | 1.7501173E-29 | -4.644025E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.69 | mm | 0.363 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
