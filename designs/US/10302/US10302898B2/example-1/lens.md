# Camera lens, 12 elements, 34.931 mm, f/1.44

- lens: US10302898B2/example-1
- source: US10302898B2
- example: Example 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.931
- f_number: 1.44
- half_field_deg: 33.01
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system, imaging optical device,
and digital appliance". It has 12 elements and 4 aspheric surfaces. The focal length is 34.931 mm at
f/1.44, with a half field of 33.01 degrees.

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
- Half field: 33.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.678 | 2.5 | 1.7236 / 55 | element 1 |
| 2 | 30.058 | 24.27 | air |  |
| 3 | -31.127 | 2 | 1.7637 / 27.3 | element 2 |
| 4 | 48.439 | 13.22 | 1.7277 / 54.8 | element 3 |
| 5 | -44.935 | 0.3 | air |  |
| 6 | 110.238 | 9.21 | 1.93 / 22 | element 4 |
| 7 | -93.297 | 0.3 | air |  |
| 8 | 40.391 | 8.45 | 1.7299 / 54.6 | element 5 |
| 9 | 386.035 | 1.28 | air |  |
| 10 | 417.255 | 1.6 | 1.7249 / 28.6 | element 6 |
| 11 | 43.165 | 7.69 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 39.348 | 1.6 | 1.93 / 22 | element 7 |
| 14 | 32.525 | 13.33 | air |  |
| 15 | 43.619 | 4.31 | 1.7308 / 40.5 | element 8, asphere |
| 16 | 141.092 | 4.34 | air | asphere |
| 17 | -32.155 | 1.3 | 1.8081 / 22.8 | element 9 |
| 18 | 119.706 | 3.18 | air |  |
| 19 | 69.704 | 7 | 1.7308 / 40.5 | element 10, asphere |
| 20 | -28.125 | 3.49 | air | asphere |
| 21 | -40.91 | 1.6 | 1.93 / 22 | element 11 |
| 22 | -99.981 | 0.5 | air |  |
| 23 | -155 | 4.54 | 1.8074 / 40.4 | element 12 |
| 24 | -46.877 | 23.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -9.12283E-06 | -1.58128E-08 | -1.05413E-11 | -2.82868E-13 |
| 16 | 0 | -1.66769E-05 | -6.76994E-09 | -2.71954E-11 | -6.87133E-14 |
| 19 | 0 | -1.34442E-05 | 5.25316E-09 | 0 | 0 |
| 20 | 0 | 3.82463E-06 | -1.24179E-08 | 1.98894E-11 | -5.89532E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.931 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.49 | mm | 0.094 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it.
