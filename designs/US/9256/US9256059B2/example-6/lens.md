# Camera lens, 18 elements, 18.5 mm, f/3.6

- lens: US9256059B2/example-6
- source: US9256059B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.6
- half_field_deg: 30.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital appliance". It has 18 elements and 4 aspheric surfaces. The focal length is 18.5 mm at
f/3.6, with a half field of 30.28 degrees.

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
- Half field: 30.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.585 | 2.3 | 1.68447 / 53.68 | element 1 |
| 2 | 22.605 | 5.75 | air |  |
| 3 | 41.517 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 31 | 1.8 | 1.61797 / 63.4 | element 3 |
| 5 | 18.696 | 8.04 | air |  |
| 6 | 427.972 | 1.7 | 1.8042 / 46.5 | element 4 |
| 7 | 28.437 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 23.478 | 7.12 | air | asphere |
| 9 | 42.076 | 5.19 | 1.68893 / 31.16 | element 6 |
| 10 | -156.518 | 26.86 | air |  |
| 11 | 40.556 | 2 | 1.83481 / 42.72 | element 7 |
| 12 | 21.529 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 21.529 | 3.68 | 1.5977 / 51.25 | element 9 |
| 14 | -199.895 | 6.07 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 20.614 | 6.63 | 1.55421 / 50.56 | element 10 |
| 17 | -26.708 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -26.708 | 2.5 | 1.83481 / 42.72 | element 12 |
| 19 | -82.29 | 1 | air |  |
| 20 | 51.558 | 1.94 | 1.83481 / 42.72 | element 13 |
| 21 | 11.479 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 11.479 | 6.78 | 1.497 / 81.6 | element 15 |
| 23 | -26.044 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -26.044 | 2 | 1.78347 / 45.49 | element 17 |
| 25 | 60.275 | 1.45 | air |  |
| 26 | 1000.07 | 4.25 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -24.363 | 37.7 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.626 | 1.579E-05 | -2.108E-09 | -1.058E-12 | 3.548E-14 | -2.952E-17 | -9.759E-21 |
| 8 | -4.25 | 3.205E-05 | -1.22E-07 | 2.152E-10 | -3.609E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 2.4E-05 | 1.127E-07 | 2.441E-09 | 7.976E-12 | 0 | 0 |
| 27 | -13.833 | -9.435E-05 | 1.151E-06 | -7.973E-09 | 5.512E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
