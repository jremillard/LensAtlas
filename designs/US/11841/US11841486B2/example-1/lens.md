# Camera lens, 13 elements, 51.529 mm, f/1.03

- lens: US11841486B2/example-1
- source: US11841486B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.529
- f_number: 1.03
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 51.529 mm at f/1.03, with a half field of
15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -202.46222 | 2.4 | 1.6175 / 36.25 | element 1 |
| 2 | 84.17703 | 10.655 | air |  |
| 3 | 116.82988 | 10 | 1.4586 / 90.19 | element 2 |
| 4 | -99.70316 | 1.01 | air |  |
| 5 | 58.97589 | 6.168 | 2.00272 / 19.32 | element 3 |
| 6 | 157.48112 | 0.2 | air |  |
| 7 | 39.80574 | 10.25 | 1.59282 / 68.62 | element 4 |
| 8 | 93.85195 | 0.2 | air |  |
| 9 | 32.50135 | 7.91 | 1.53945 / 63.48 | element 5 |
| 10 | 113.27635 | 1.5 | 1.85896 / 22.73 | element 6 |
| 11 | 30.0896 | 2.35 | air |  |
| 12 | 48.57213 | 1.5 | 1.98613 / 16.48 | element 7 |
| 13 | 23.70172 | 7 | air |  |
| 14 | infinity | 11 | air | stop |
| 15 | -16.62654 | 1.8 | 1.68948 / 31.02 | element 8, asphere |
| 16 | -20.47694 | 0.2 | air | asphere |
| 17 | 46.52462 | 7.524 | 1.95375 / 32.32 | element 9 |
| 18 | -24.94567 | 1.11 | 1.78555 / 25.72 | element 10 |
| 19 | 32.9245 | 1.205 | air |  |
| 20 | 53.58123 | 8.896 | 1.95375 / 32.32 | element 11 |
| 21 | -21.67977 | 1.21 | 1.63849 / 34.39 | element 12 |
| 22 | 121.65386 | 1.004 | air |  |
| 23 | 350 | 2 | 1.90602 / 23.33 | element 13 |
| 24 | -350 | 12.401 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 15 | 0 | 1.4134736E-05 | 2.6259559E-05 | -3.3907589E-06 | -2.4053109E-07 | 1.0812258E-07 | -2.4866912E-09 | -1.7843185E-09 |
| 16 | 0 | 1.5709981E-05 | 2.5965284E-05 | -4.247536E-06 | -1.2459177E-08 | 1.0406812E-07 | -8.5930892E-09 | -1.0929846E-09 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 15 | 1.2258615E-10 | 1.6697433E-11 | -1.831739E-12 | -7.6120774E-14 | 1.4012767E-14 | 2.5265457E-17 | -5.5017957E-17 |
| 16 | 1.6907154E-10 | 4.3662373E-12 | -1.5987613E-12 | 1.5986683E-14 | 8.3615812E-15 | -2.3879418E-16 | -2.3215598E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 15 | 1.1014057E-18 | 8.7746514E-20 | -2.9531051E-21 |
| 16 | 9.2450531E-19 | 2.6760815E-20 | -1.2643529E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.529 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
