# Wide-angle lens, 7 elements, 2.302 mm, f/2.1

- lens: US9606334B2/example-5
- source: US9606334B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.302
- f_number: 2.1
- half_field_deg: 54.65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 7 elements and 4 aspheric surfaces. The focal length is 2.302 mm at f/2.1, with a half field
of 54.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.646 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4935 | 1 | 1.50956 / 56.5 | element 1 |
| 2 | 2.764 | 1.3 | air | asphere |
| 3 | 9.4935 | 1 | 1.50956 / 56.5 | element 2 |
| 4 | 2.764 | 1.3 | air | asphere |
| 5 | -10.3061 | 2.5 | 1.50596 / 56.5 | element 3 |
| 6 | -8 | 0.45 | air |  |
| 7 | 3.3037 | 0.75 | 1.8 / 29.9 | element 4 |
| 8 | 2.6351 | 0.4 | air |  |
| 9 | 4.4585 | 2.5 | 1.50956 / 56.5 | element 5, asphere |
| 10 | -4.0654 | 0.1 | air | asphere |
| 11 | infinity | 0.92 | air | stop |
| 12 | 8.146 | 2.3 | 1.804 / 46.6 | element 6 |
| 13 | -3.4346 | 0.18 | air |  |
| 14 | -2.9953 | 1 | 1.92286 / 18.9 | element 7 |
| 15 | -15.7174 | 0.2 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.73 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.20608E-04 | 4.23305E-08 | 1.00712E-12 | 1.81576E-17 | 2.93434E-22 |
| 4 | 0 | 2.20608E-04 | 4.23305E-08 | 1.00712E-12 | 1.81576E-17 | 2.93434E-22 |
| 9 | 0 | -3.10808E-03 | 6.03229E-09 | 2.16407E-13 | 1.59861E-18 | 0 |
| 10 | 0 | -4.06696E-04 | 5.63126E-08 | 3.87544E-13 | 1.67366E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.302 | mm | 0.00921 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.764 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
