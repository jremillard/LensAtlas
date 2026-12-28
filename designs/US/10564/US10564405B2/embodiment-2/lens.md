# Wide-angle lens, 8 elements, 0.95 mm, f/2.18

- lens: US10564405B2/embodiment-2
- source: US10564405B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2.18
- half_field_deg: 120
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Super wide-angle optical
system". It has 8 elements and 6 aspheric surfaces. The focal length is 0.95 mm at f/2.18, with a
half field of 120 degrees.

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
- Half field: 120.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.715 | 2 | 1.835 / 42.72 | element 1 |
| 2 | 7.155 | 2.38 | air |  |
| 3 | 11.053 | 0.8 | 1.773 / 49.62 | element 2 |
| 4 | 3.886 | 2.05 | air |  |
| 5 | 35.342 | 0.6 | 1.74 / 59.1 | element 3, asphere |
| 6 | 2.7 | 1.98 | air | asphere |
| 7 | -4.1 | 1.63 | 1.697 / 55.46 | element 4 |
| 8 | -45 | 0.33 | air |  |
| 9 | 3.949 | 2.25 | 1.805 / 40.9 | element 5, asphere |
| 10 | -9.538 | 0.87 | air | asphere |
| 11 | infinity | 0.8 | air | stop in the patent, stop |
| 12 | 2.6 | 2.02 | 1.497 / 81.61 | element 6 |
| 13 | -2.6 | 0.3 | 1.923 / 20.88 | element 7 |
| 14 | 5.023 | 0.16 | air |  |
| 15 | 4.213 | 1.46 | 1.74 / 59.1 | element 8, asphere |
| 16 | -2.86 | 0.71 | air | asphere |
| 17 | infinity | 0.3 | 1.517 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.892892E-03 | -2.158396E-04 | -9.654502E-06 | 7.01999E-07 |
| 6 | -1 | 4.137913E-03 | 1.999401E-03 | -1.680804E-04 | 1.46057E-05 |
| 9 | 0 | -1.675004E-03 | 4.028469E-04 | -2.526123E-06 | 0 |
| 10 | 0 | 3.439272E-03 | 5.624994E-04 | 1.25007E-06 | 0 |
| 15 | 0 | -6.35044E-03 | 1.350301E-03 | 2.333793E-05 | 0 |
| 16 | 0 | 2.009844E-02 | -3.926191E-04 | 5.144062E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
