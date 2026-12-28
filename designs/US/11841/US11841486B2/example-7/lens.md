# Camera lens, 13 elements, 48.22 mm, f/1.04

- lens: US11841486B2/example-7
- source: US11841486B2
- example: Example 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.22
- f_number: 1.04
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 48.22 mm at f/1.04, with a half field of
16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -204.30501 | 2.8 | 1.81294 / 24.35 | element 1 |
| 2 | 81.96794 | 13.01 | air |  |
| 3 | 137.60012 | 7 | 2.1042 / 17.02 | element 2 |
| 4 | -656.31103 | 3.75 | air |  |
| 5 | 69.54614 | 12 | 1.57265 / 62.21 | element 3 |
| 6 | 267.60481 | 0.193 | air |  |
| 7 | 88.85695 | 9.422 | 1.43875 / 94.66 | element 4 |
| 8 | -2937.87944 | 0.1 | air |  |
| 9 | 96.07701 | 5 | 1.43875 / 94.66 | element 5 |
| 10 | 181.83582 | 0.1 | air |  |
| 11 | 33.17157 | 12 | 1.883 / 39.22 | element 6 |
| 12 | -374.98026 | 1.51 | 1.7653 / 26.82 | element 7 |
| 13 | 66.58003 | 1.5 | air |  |
| 14 | 97.44593 | 1.5 | 1.9672 / 17.42 | element 8 |
| 15 | 21.58463 | 7 | air |  |
| 16 | infinity | 10.1 | air | stop |
| 17 | -22.85203 | 1.1 | 1.56026 / 43.7 | element 9 |
| 18 | 22.46642 | 7.4 | 1.883 / 39.22 | element 10 |
| 19 | -31.8344 | 1 | air |  |
| 20 | -30.58326 | 1.8 | 1.66113 / 32.78 | element 11, asphere |
| 21 | 340.35421 | 0.1 | air | asphere |
| 22 | 55.88143 | 6.486 | 1.81271 / 42.14 | element 12 |
| 23 | -26.2903 | 1.21 | 1.70642 / 29.68 | element 13 |
| 24 | -49.33676 | 14.973 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | -2.1813953E-05 | 5.5899615E-06 | 8.3363623E-08 | -1.9184059E-07 | 1.9586298E-08 | 2.8981856E-09 | -6.6105638E-10 |
| 21 | 0 | 5.6632078E-06 | 4.4402595E-06 | -4.7071845E-07 | 1.598253E-08 | 6.7572477E-09 | -1.5590421E-09 | -1.1726148E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 20 | -1.9888631E-11 | 1.0581175E-11 | 8.0018964E-15 | -9.7926487E-14 | 7.505578E-16 | 5.339813E-16 | -4.299277E-18 |
| 21 | 2.4116692E-11 | -4.5950671E-13 | -1.8648724E-13 | 3.8358049E-15 | 7.9215688E-16 | -7.7662214E-18 | -1.7496474E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 20 | -1.5949215E-18 | 7.7287369E-21 | 2.0144963E-21 |
| 21 | -2.1852378E-20 | 1.5557319E-21 | 7.8155637E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.22 | mm | 0.193 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
