# Camera lens, 13 elements, 1 mm, f/2.44

- lens: US9746638B2/example-6
- source: US9746638B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.44
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.44, with a half field of 13.5
degrees.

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
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.61934 | 0.093 | 1.84666 / 23.78 | element 1 |
| 2 | 1.72334 | 0.005 | air |  |
| 3 | 0.43604 | 0.041 | 1.48749 / 70.24 | element 2 |
| 4 | 0.27712 | 0.195 | air |  |
| 5 | -0.92133 | 0.033 | 1.89286 / 20.36 | element 3 |
| 6 | 1.01512 | 0.012 | air |  |
| 7 | 3.06084 | 0.039 | 1.95375 / 32.32 | element 4 |
| 8 | -0.77461 | 0.111 | air |  |
| 9 | -0.27896 | 0.045 | 1.69895 / 30.13 | element 5 |
| 10 | 23.75973 | 0.092 | 1.72916 / 54.68 | element 6 |
| 11 | -0.3546 | 0.003 | air |  |
| 12 | 2.50792 | 0.033 | 1.883 / 40.76 | element 7 |
| 13 | -1.06703 | 0.003 | air |  |
| 14 | infinity | 0.081 | air | stop |
| 15 | -3.27219 | 0.033 | 1.90366 / 31.31 | element 8 |
| 16 | 0.7876 | 0.013 | air |  |
| 17 | -11.67494 | 0.033 | 2.10205 / 16.77 | element 9, asphere |
| 18 | -1.78157 | 0.696 | air | asphere |
| 19 | -1.64036 | 0.033 | 1.816 / 46.62 | element 10 |
| 20 | -0.82667 | 0.003 | air |  |
| 21 | -115.22976 | 0.033 | 1.804 / 46.58 | element 11 |
| 22 | -1.56241 | 0.003 | air |  |
| 23 | 1.27176 | 0.038 | 1.497 / 81.54 | element 12 |
| 24 | 6.57624 | 0.003 | air |  |
| 25 | 0.56978 | 0.033 | 1.48749 / 70.24 | element 13 |
| 26 | 0.41379 | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 2831.6868 | 7.013949E+00 | 8.5714585E+01 | -4.1131414E+02 | 2.2178514E+04 |
| 18 | -187.73334 | 2.791437E+00 | 1.7878428E+02 | -2.0318768E+03 | 4.1310586E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
