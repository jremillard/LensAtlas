# Camera lens, 18 elements, 18.36 mm, f/3.6

- lens: US9256059B2/example-5
- source: US9256059B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.36
- f_number: 3.6
- half_field_deg: 30.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital appliance". It has 18 elements and 4 aspheric surfaces. The focal length is 18.36 mm at
f/3.6, with a half field of 30.46 degrees.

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
- Half field: 30.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.16 | 2.3 | 1.72916 / 54.67 | element 1 |
| 2 | 22.528 | 6.58 | air |  |
| 3 | 49.006 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 34.972 | 1.8 | 1.72916 / 54.67 | element 3 |
| 5 | 20.582 | 6.82 | air |  |
| 6 | 140.113 | 2.83 | 1.8042 / 46.5 | element 4 |
| 7 | 26.861 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 22.282 | 6.38 | air | asphere |
| 9 | 38.568 | 5.53 | 1.68893 / 31.16 | element 6 |
| 10 | -174.256 | 27.19 | air |  |
| 11 | 45.249 | 2 | 1.83512 / 41.83 | element 7 |
| 12 | 23.574 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 23.574 | 3.39 | 1.62745 / 50.43 | element 9 |
| 14 | -229.978 | 6.13 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 20.4 | 6.36 | 1.55344 / 50.79 | element 10 |
| 17 | -26.81 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -26.81 | 2.5 | 1.83481 / 42.72 | element 12 |
| 19 | -85.945 | 1 | air |  |
| 20 | 55.65 | 2 | 1.83492 / 42.42 | element 13 |
| 21 | 12.055 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 12.055 | 6.97 | 1.50026 / 80.83 | element 15 |
| 23 | -20.892 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -20.892 | 2 | 1.755 / 47.38 | element 17 |
| 25 | 62.339 | 1.23 | air |  |
| 26 | 1000.024 | 4.18 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -23.764 | 37.73 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.652 | 1.46E-05 | 1.409E-08 | -7.462E-11 | 1.315E-13 | -2.952E-17 | -9.759E-21 |
| 8 | -4.451 | 3.729E-05 | -1.113E-07 | 3.954E-11 | 1.091E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 2.144E-05 | 2.084E-07 | 1.101E-09 | 1.498E-11 | 0 | 0 |
| 27 | -12.499 | -9.038E-05 | 1.124E-06 | -7.338E-09 | 5.385E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.36 | mm | 0.0734 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
