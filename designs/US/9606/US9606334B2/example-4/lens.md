# Wide-angle lens, 7 elements, 2.397 mm, f/2.1

- lens: US9606334B2/example-4
- source: US9606334B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.397
- f_number: 2.1
- half_field_deg: 53.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 7 elements and 4 aspheric surfaces. The focal length is 2.397 mm at f/2.1, with a half field
of 53.59 degrees.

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
- Half field: 53.5945 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2667 | 0.75 | 1.5345 / 55.7 | element 1 |
| 2 | 2.8419 | 1.3 | air |  |
| 3 | 14.4549 | 1 | 1.5345 / 55.7 | element 2, asphere |
| 4 | 2.419 | 1.2 | air | asphere |
| 5 | 31.3361 | 2.5 | 1.5345 / 55.7 | element 3 |
| 6 | -9.8855 | 0.17 | air |  |
| 7 | infinity | 0.28 | air | stop |
| 8 | 4.3648 | 0.75 | 1.85026 / 32.3 | element 4 |
| 9 | 3.0157 | 0.2 | air |  |
| 10 | 3.9751 | 2.7 | 1.5345 / 55.7 | element 5, asphere |
| 11 | -3.7399 | 1.02 | air | asphere |
| 12 | 5.2671 | 2.38 | 1.618 / 63.4 | element 6 |
| 13 | -3.7569 | 0.1 | air |  |
| 14 | -3.4754 | 1.19 | 1.92286 / 20.9 | element 7 |
| 15 | -43.934 | 0.2 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.73 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.092 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.52451E-06 | 1.72383E-08 | 4.92897E-13 | 1.0585E-17 |
| 4 | 0 | 2.75594E-04 | -5.18352E-10 | -2.41649E-14 | -3.6333E-19 |
| 10 | 0 | 6.68242E-04 | -8.64328E-09 | -6.21435E-14 | -2.24531E-19 |
| 11 | 0 | 9.57207E-04 | -6.00869E-09 | 2.12425E-14 | 5.3343E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.397 | mm | 0.00959 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.575 | mm | 0.0103 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
