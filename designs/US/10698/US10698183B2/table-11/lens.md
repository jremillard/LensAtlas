# Wide-angle lens, 7 elements, 5.002 mm, f/1.46

- lens: US10698183B2/table-11
- source: US10698183B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.002
- f_number: 1.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.002 mm at f/1.46, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.838 | 1.912 | 1.77377 / 47.2 | element 1, asphere |
| 2 | 2.84 | 2.778 | air | asphere |
| 3 | -5.571 | 2.187 | 1.90366 / 31.3 | element 2 |
| 4 | -7.308 | -0.351 | air |  |
| 5 | infinity | 2.03 | air | stop |
| 6 | 91.273 | 4.003 | 1.90366 / 31.3 | element 3 |
| 7 | -14.914 | 0.19 | air |  |
| 8 | infinity | 0.589 | air |  |
| 9 | 9.249 | 4.003 | 1.4971 / 81.6 | element 4, asphere |
| 10 | -9.98 | 0.105 | air | asphere |
| 11 | -35.039 | 0.745 | 1.84666 / 23.8 | element 5 |
| 12 | 7.991 | 3.758 | 1.4971 / 81.6 | element 6 |
| 13 | -11.483 | -0.696 | air |  |
| 14 | infinity | 1.122 | air |  |
| 15 | 10.06 | 3.166 | 1.55332 / 71.7 | element 7, asphere |
| 16 | 16.231 | 3.866 | air | asphere |
| 17 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.018 | -2.41654E-03 | -4.19297E-06 | 2.47966E-06 | -8.14826E-08 | 8.41214E-10 |
| 2 | -0.6817 | -3.41489E-03 | 3.30237E-05 | 1.46356E-05 | -1.69091E-06 | 1.50548E-07 |
| 9 | 0 | -1.50411E-04 | -6.08936E-06 | 1.26111E-06 | -6.35974E-08 | 1.35085E-09 |
| 10 | 0 | 2.41967E-04 | 1.34168E-05 | 3.97623E-07 | -3.37226E-08 | 9.3253E-10 |
| 15 | 0 | -1.03359E-03 | 1.8363E-05 | -9.59413E-07 | 3.60112E-08 | -3.09546E-10 |
| 16 | 0 | -1.91771E-03 | 3.87362E-05 | -1.14759E-06 | 3.88443E-08 | -2.75049E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.002 | mm | 0.02 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
