# Zoom lens, 10 elements, 7.62 mm, f/2.8

- lens: US7283310B2/example-7
- source: US7283310B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.62
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.62 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.547 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 28.125 | 3.74 | 1.741 / 52.64 | element 2 |
| 3 | -515.323 | 0.8 | air |  |
| 4 | 113.058 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.726 | 2.1 | air |  |
| 6 | 49.992 | 0.8 | 1.72916 / 54.68 | element 4 |
| 7 | 15.477 | 1.2 | air |  |
| 8 | 12.924 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 31.975 | 23.6 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.72 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -50.924 | 0.1 | air | asphere |
| 13 | 6.499 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 12.219 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 12.219 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.3 | 7.7 | air |  |
| 17 | 10.928 | 2.2 | 1.48749 / 70.23 | element 10 |
| 18 | 112.609 | 1.37 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.7632 | 2.0904E-04 | 1.3037E-06 | -2.7669E-08 |
| 12 | -11.2945 | 7.5754E-05 | 1.3305E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.62 | mm | 0.0305 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 16, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
