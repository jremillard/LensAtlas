# Wide-angle lens, 10 elements, 4.16 mm, f/1.6

- lens: US9726867B2/example-1
- source: US9726867B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 1.6
- half_field_deg: 63.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.16 mm at
f/1.6, with a half field of 63.3 degrees.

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
- Half field: 63.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.8638 | 1.2 | 1.58313 / 59.38 | element 1 |
| 2 | 12.7415 | 5.92 | air |  |
| 3 | 110.0711 | 1.1 | 1.62041 / 60.29 | element 2 |
| 4 | 11.7529 | 8.9 | air |  |
| 5 | -45.1104 | 3.21 | 1.59522 / 67.74 | element 3 |
| 6 | 15.084 | 3.9 | 1.7495 / 35.28 | element 4 |
| 7 | -38.8036 | 0.26 | air |  |
| 8 | -28.0067 | 0.8 | 1.717 / 47.92 | element 5 |
| 9 | -258.557 | 14.89 | air |  |
| 10 | infinity | 8.28 | air | stop |
| 11 | 13.2964 | 3.21 | 1.4971 / 81.56 | element 6, asphere |
| 12 | -65.5128 | 0.51 | air | asphere |
| 13 | infinity | 0.71 | 1.48749 / 70.23 | element 7 |
| 14 | 9.553 | 5.35 | 1.497 / 81.54 | element 8 |
| 15 | -15.4133 | 0.1 | air |  |
| 16 | 30.3341 | 1.97 | 1.801 / 34.97 | element 9 |
| 17 | 7.576 | 4.31 | 1.497 / 81.54 | element 10 |
| 18 | -49.2267 | 7.5 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 4.5418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.4271945 | -6.7044059E-05 | -4.9133089E-05 | 9.3050441E-06 | -1.160489E-06 | 1.3435898E-07 | -2.1016328E-08 | 6.8453571E-11 |
| 12 | -8.3171805 | 1.6689319E-04 | -5.9818843E-05 | 7.8579544E-06 | 4.7505228E-07 | -1.2472304E-07 | -1.9681347E-08 | 1.8261761E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
