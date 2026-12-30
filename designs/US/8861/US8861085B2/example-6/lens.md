# Camera lens, 10 elements, 24.5 mm, f/2.86

- lens: US8861085B2/example-6
- source: US8861085B2
- example: Example 6, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 2.86
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fixed focal length lens having image
stabilization function and optical apparatus". It has 10 elements and 2 aspheric surfaces. The focal
length is 24.5 mm at f/2.86, with a half field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.729 | 3.73 | 1.51633 / 64.1 | element 1 |
| 2 | 154.249 | 0.1 | air |  |
| 3 | 67.16 | 2.03 | 1.744 / 44.8 | element 2 |
| 4 | 22.414 | 3.97 | air |  |
| 5 | 52.136 | 3.57 | 1.6516 / 58.5 | element 3 |
| 6 | -452.984 | 0.2 | air |  |
| 7 | 31.951 | 1.59 | 1.60738 / 56.8 | element 4 |
| 8 | 11.308 | 7.54 | air |  |
| 9 | -33.378 | 2.5 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -46.627 | 1.42 | air |  |
| 11 | 30.194 | 7.69 | 1.84666 / 23.9 | element 6 |
| 12 | 85.014 | 2.99 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 522.202 | 2.89 | 1.7725 / 49.6 | element 7 |
| 15 | -23.193 | 3.64 | air |  |
| 16 | -15.762 | 1.8 | 1.80518 / 25.4 | element 8 |
| 17 | 133.163 | 0.45 | air |  |
| 18 | 859.482 | 3.2 | 1.72916 / 54.7 | element 9 |
| 19 | -19.477 | 0.15 | air |  |
| 20 | -34.964 | 2.54 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -17.848 | 37.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 7.32644E-07 | -6.31619E-08 | 4.0631E-10 | -1.8951E-12 |
| 20 | 0 | -2.72628E-05 | 7.14587E-08 | -1.82055E-09 | 1.03238E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
