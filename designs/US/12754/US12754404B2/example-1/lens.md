# Zoom lens, 24 elements, 7.58 mm, f/1.8

- lens: US12754404B2/example-1
- source: US12754404B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.58
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 24 elements and 2 aspheric surfaces. The focal length is 7.58 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.059 | 1.5 | 1.76634 / 35.8 | element 1 |
| 2 | 133.529 | 5.1 | air |  |
| 3 | 181.054 | 11.74 | 1.43387 / 95.1 | element 2 |
| 4 | -127.668 | 0.2 | air |  |
| 5 | 257.936 | 7.03 | 1.43387 / 95.1 | element 3 |
| 6 | -257.936 | 7.09 | air |  |
| 7 | 165.831 | 5.74 | 1.43387 / 95.1 | element 4 |
| 8 | 1350.737 | 0.15 | air |  |
| 9 | 126.151 | 11.11 | 1.43387 / 95.1 | element 5 |
| 10 | -221.313 | 0.49 | air |  |
| 11 | 63.698 | 5.87 | 1.76385 / 48.5 | element 6 |
| 12 | 108.416 | 0.7 | air |  |
| 13 | 107.013 | 0.85 | 2.0509 / 26.9 | element 7, asphere |
| 14 | 12.679 | 5.36 | air |  |
| 15 | -30.111 | 0.6 | 1.883 / 40.8 | element 8 |
| 16 | -401.121 | 6.78 | 1.89286 / 20.4 | element 9 |
| 17 | -10.83 | 0.65 | 2.001 / 29.1 | element 10 |
| 18 | -126.5 | 0.18 | air |  |
| 19 | 53.124 | 2.75 | 1.78472 / 25.7 | element 11 |
| 20 | -139.718 | 68.05 | air |  |
| 21 | -36.661 | 0.9 | 1.95375 / 32.3 | element 12 |
| 22 | 125.708 | 3.28 | 1.92286 / 18.9 | element 13 |
| 23 | -79.329 | 1.81 | air |  |
| 24 | 270.503 | 6.86 | 1.7725 / 49.6 | element 14 |
| 25 | -47.332 | 0.15 | air | asphere |
| 26 | 43.458 | 1.1 | 1.89286 / 20.4 | element 15 |
| 27 | 25.98 | 7.23 | 1.64 / 60.1 | element 16 |
| 28 | 201.186 | 3.17 | air |  |
| 29 | infinity | 2.48 | air | stop |
| 30 | -131.227 | 3.4 | 1.84666 / 23.8 | element 17 |
| 31 | -38.975 | 0.9 | 1.816 / 46.6 | element 18 |
| 32 | 519.453 | 35 | air |  |
| 33 | 45.791 | 4.93 | 1.7552 / 27.5 | element 19 |
| 34 | -176.937 | 2.78 | air |  |
| 35 | 367.396 | 0.9 | 2.001 / 29.1 | element 20 |
| 36 | 22.124 | 6.97 | 1.497 / 81.5 | element 21 |
| 37 | -88.326 | 0.2 | air |  |
| 38 | 357.352 | 4.77 | 1.48749 / 70.2 | element 22 |
| 39 | -28.36 | 0.9 | 1.883 / 40.8 | element 23 |
| 40 | -204.507 | 0.15 | air |  |
| 41 | 43.617 | 6.23 | 1.48749 / 70.2 | element 24 |
| 42 | -42.794 | 4 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 45 | infinity | 6.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 13 | 1.99983 | 1.77649E-05 | -5.29341E-08 | 3.29999E-10 | 1.02584E-11 | -2.22171E-13 | 1.50679E-15 | -3.44562E-18 |
| 25 | -0.191921 | 8.11367E-07 | 7.19921E-09 | -1.46342E-10 | 1.41032E-12 | -6.88616E-15 | 1.65877E-17 | -1.56715E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.58 | mm | 0.0303 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.21 | mm | 0.161 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 20, 23, 28 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
