# Wide-angle lens, 14 elements, 2.4 mm, f/1.84

- lens: US9477081B2/example-4
- source: US9477081B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 1.84
- half_field_deg: 58.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and 2 aspheric surfaces. The focal length is 2.4 mm at f/1.84, with a half field of
58.3 degrees.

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
- Half field: 58.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.362 | 1.58913 / 61.25 | element 1, asphere |
| 2 | 13.53995 | 3.615 | air | asphere |
| 3 | 23.41074 | 0.802 | 1.497 / 81.54 | element 2 |
| 4 | 5.3714 | 3.189 | air |  |
| 5 | -17.51861 | 0.802 | 1.497 / 81.54 | element 3 |
| 6 | 6.35685 | 0.996 | air |  |
| 7 | 50.23452 | 0.939 | 1.92286 / 18.9 | element 4 |
| 8 | 14.30412 | 3.307 | 1.738 / 32.26 | element 5 |
| 9 | -8.91804 | 0.252 | air |  |
| 10 | -6.39941 | 2.65 | 1.7725 / 49.6 | element 6 |
| 11 | -11.37607 | 1.084 | air |  |
| 12 | 31.70089 | 3.416 | 1.804 / 46.58 | element 7 |
| 13 | 4.95924 | 3.314 | 1.59551 / 39.24 | element 8 |
| 14 | -25.9754 | 1.002 | air |  |
| 15 | infinity | 0.851 | air | stop |
| 16 | 7.5022 | 0.76 | 1.71299 / 53.87 | element 9 |
| 17 | 5.16773 | 3.26 | 1.497 / 81.54 | element 10 |
| 18 | -11.04697 | 0.171 | air |  |
| 19 | 21.3561 | 0.802 | 1.883 / 40.76 | element 11 |
| 20 | 5.53129 | 2.97 | 1.43875 / 94.93 | element 12 |
| 21 | -15.82839 | 0.171 | air |  |
| 22 | 7.75467 | 3.556 | 1.43875 / 94.93 | element 13 |
| 23 | -7.12964 | 0.81 | 1.883 / 40.76 | element 14 |
| 24 | -14.68923 | 1 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 3.998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45.188791 | 3.3444915E-03 | -9.650052E-04 | 1.1911617E-04 | -6.0616494E-06 | -5.030706E-08 | 1.0926306E-08 | 3.3164664E-10 |
| 2 | -0.39217937 | 3.6885237E-03 | -9.9882094E-04 | 9.720697E-05 | -3.6347312E-06 | 3.8176255E-08 | -7.3667705E-10 | 5.1752922E-10 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 1 | 5.3416634E-11 | -1.1291363E-11 | 3.3818303E-13 | 5.747317E-15 |
| 2 | 2.0885563E-11 | -1.3452948E-11 | 4.7610892E-13 | 1.2443537E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
