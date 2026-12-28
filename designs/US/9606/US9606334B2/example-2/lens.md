# Wide-angle lens, 6 elements, 2.417 mm, f/2.1

- lens: US9606334B2/example-2
- source: US9606334B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.417
- f_number: 2.1
- half_field_deg: 57.72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 6 elements and 4 aspheric surfaces. The focal length is 2.417 mm at f/2.1, with a half field
of 57.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.717 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1237 | 1 | 1.5345 / 55.7 | element 1 |
| 2 | 2.972 | 1.3 | air |  |
| 3 | 29.5659 | 1 | 1.5345 / 55.7 | element 2, asphere |
| 4 | 2.972 | 1.3 | air | asphere |
| 5 | 5.3181 | 2.5 | 1.5345 / 55.7 | element 3 |
| 6 | 34.6823 | 0.65 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.6676 | 2.87 | 1.5345 / 55.7 | element 4, asphere |
| 9 | -4.5949 | 1.02 | air | asphere |
| 10 | 7.1855 | 2.3 | 1.72916 / 54.7 | element 5 |
| 11 | -4.0949 | 0.18 | air |  |
| 12 | -3.71 | 1 | 1.94595 / 18 | element 6 |
| 13 | -24.4356 | 0.2 | air |  |
| 14 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.73 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.588 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.38109E-04 | -6.20222E-08 | -1.28599E-12 | -2.26229E-17 | 0 |
| 4 | 0 | 2.1065E-04 | 7.56154E-08 | 1.35389E-12 | 2.105E-17 | 2.4435E-22 |
| 8 | 0 | -2.09807E-03 | -1.03999E-07 | -1.02744E-12 | -8.00465E-18 | 0 |
| 9 | 0 | 1.94089E-03 | 1.15053E-07 | 1.35726E-12 | 1.25006E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.417 | mm | 0.00967 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.046 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
