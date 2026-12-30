# Camera lens, 13 elements, 35.125 mm, f/1.44

- lens: US10302898B2/example-5
- source: US10302898B2
- example: Example 5, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.125
- f_number: 1.44
- half_field_deg: 33.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system, imaging optical device,
and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length is 35.125 mm at
f/1.44, with a half field of 33.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 235.294 | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | 31.299 | 26.88 | air |  |
| 3 | -26.967 | 3.2 | 1.8467 / 23.8 | element 2 |
| 4 | 28171.365 | 10.46 | 1.8348 / 42.7 | element 3 |
| 5 | -35.435 | 0.3 | air |  |
| 6 | 90.815 | 7.79 | 1.9229 / 20.9 | element 4 |
| 7 | -126.369 | 0.3 | air |  |
| 8 | 201.531 | 2.45 | 1.8042 / 46.5 | element 5 |
| 9 | 217.108 | 0.3 | air |  |
| 10 | 39.977 | 9.9 | 1.5928 / 68.6 | element 6 |
| 11 | -111.591 | 2.4 | 1.8467 / 23.8 | element 7 |
| 12 | 105.778 | 4.99 | air |  |
| 13 | infinity | 2.91 | air | stop |
| 14 | 47.654 | 1.6 | 1.8052 / 25.5 | element 8 |
| 15 | 25.495 | 12.76 | air |  |
| 16 | 37.301 | 1.71 | 1.7433 / 49.2 | element 9 |
| 17 | 50.867 | 5.98 | air |  |
| 18 | -26.973 | 1.3 | 1.8052 / 25.5 | element 10 |
| 19 | -77.233 | 1 | air |  |
| 20 | 230.304 | 6.83 | 1.7308 / 40.5 | element 11, asphere |
| 21 | -29.024 | 3.44 | air | asphere |
| 22 | 741.136 | 4.71 | 1.8074 / 40.4 | element 12, asphere |
| 23 | -55.339 | 0.5 | air | asphere |
| 24 | -77.844 | 1.6 | 1.9229 / 20.9 | element 13 |
| 25 | infinity | 23.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | 2.37003E-07 | -3.06261E-09 | 2.65152E-12 | 1.65677E-14 | 0 |
| 21 | 0 | 5.86403E-06 | 7.29923E-10 | -3.9428E-13 | 2.0184E-14 | 0 |
| 22 | 0 | -6.05274E-06 | 1.74111E-08 | -8.7853E-11 | 4.1516E-13 | -2.9703E-16 |
| 23 | 0 | -3.67037E-06 | 1.99563E-08 | -6.92536E-11 | 2.7069E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.125 | mm | 0.141 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.51 | mm | 0.094 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it.
