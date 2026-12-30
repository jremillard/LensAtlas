# Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/2, 100 degrees, example 5

- lens: US6867933B2/example-5
- source: US6867933B2
- example: Example 5, table 5 in text.md
- type: wide-angle camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 7 elements and 5 aspheric surfaces. The focal length is
5.31 mm at f/2, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.795 | 7.891 | 1.493 / 58.34 | element 1, asphere |
| 2 | 4.243 | 5.201 | air | asphere |
| 3 | 16.33 | 1.228 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 556.791 | 3.692 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 6.101 | 1.645 | 1.7545 / 51.57 | element 3 |
| 7 | -4.464 | 1 | 1.7985 / 22.6 | element 4 |
| 8 | -73.509 | 1.155 | air |  |
| 9 | -7.367 | 1.458 | 1.493 / 58.34 | element 5, asphere |
| 10 | -4.051 | 3 | air | asphere |
| 11 | infinity | 0.53 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.03238E-03 | -2.30098E-06 | 2.74998E-07 | -2.21371E-09 |
| 2 | 0 | -5.0017E-03 | 1.71286E-04 | -6.47913E-06 | 1.47945E-07 |
| 3 | 0 | 2.15515E-05 | 4.95686E-05 | -1.33385E-06 | 2.68003E-08 |
| 9 | 0 | -1.3998E-02 | -5.43951E-04 | -8.19861E-05 | 7.0539E-07 |
| 10 | 0 | -9.99308E-03 | 2.97384E-04 | -4.42063E-05 | 7.60229E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | Example 5, table 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
