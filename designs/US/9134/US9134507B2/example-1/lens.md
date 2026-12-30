# Camera lens, 7 elements, 18.32 mm, f/2.85

- lens: US9134507B2/example-1
- source: US9134507B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.32
- f_number: 2.85
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal device". It has 7 elements and 2 aspheric surfaces. The focal length is 18.32 mm at f/2.85,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.692 | 0.8 | 1.58313 / 59.46 | element 1 |
| 2 | 20.888 | 1.33 | air | asphere |
| 3 | -20.058 | 0.8 | 1.71736 / 29.5 | element 2 |
| 4 | -68.248 | 0.2 | air |  |
| 5 | 17.593 | 0.8 | 1.76182 / 26.61 | element 3 |
| 6 | 9.64 | 2.44 | 1.83481 / 42.72 | element 4 |
| 7 | -22.161 | 1.52 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 14.09 | 3.1 | 1.83481 / 42.72 | element 5 |
| 10 | -9.782 | 0.81 | 1.6727 / 32.17 | element 6 |
| 11 | 12.779 | 2.26 | air |  |
| 12 | -10.864 | 1.2 | 1.8061 / 40.73 | element 7 |
| 13 | -12.678 | 11.73 | air | asphere |
| 14 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.499562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 7.01177 | 1.70754E-04 | -3.4194E-07 | 1.25705E-07 | -2.19437E-09 |
| 13 | -2.16285 | 1.26506E-04 | 3.79544E-06 | 8.67908E-08 | -3.66733E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.32 | mm | 0.0733 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
