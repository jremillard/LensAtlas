# Miniature camera lens, 5 elements, 3.833 mm, f/2.8

- lens: US8654242B2/example-16
- source: US8654242B2
- example: Numerical Example 16, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.833
- f_number: 2.8
- half_field_deg: 37.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.833 mm at f/2.8, with a half field of 37.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.616 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.564 | 0.602 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -5.743 | 0.05 | air | asphere |
| 4 | 2.629 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.361 | 0.646 | air | asphere |
| 6 | 13.428 | 1.022 | 1.48749 / 70.24 | element 3, asphere |
| 7 | -2.149 | 0.321 | air | asphere |
| 8 | -1.822 | 0.5 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -0.97 | 0.05 | air | asphere |
| 10 | 4.628 | 0.5 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 0.782 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.9608 | -9.5983E-03 | 3.0883E-02 | -7.2346E-02 | 2.1025E-02 | 9.7897E-02 | -9.4586E-02 |
| 3 | 28.353 | 6.7644E-02 | -4.5061E-02 | 3.5817E-02 | 1.0007E-01 | -2.2152E-01 | 1.3391E-01 |
| 4 | -1.148 | -7.1235E-02 | 4.9735E-02 | -2.834E-03 | 4.1054E-03 | -1.8562E-02 | 9.5533E-03 |
| 5 | -3.6224 | 2.5104E-03 | 3.5539E-02 | -2.8851E-02 | 3.3679E-02 | -2.5969E-02 | 7.9555E-03 |
| 6 | 13.124 | 3.5815E-03 | -1.1575E-02 | 1.0775E-02 | -3.2982E-03 | 5.009E-04 | 5.2062E-05 |
| 7 | -0.08908 | -1.0322E-03 | 3.5342E-03 | 2.1631E-03 | 1.186E-03 | -1.1543E-03 | 3.6606E-04 |
| 8 | -0.074417 | 1.0774E-02 | 2.4251E-02 | 3.6871E-03 | -2.3051E-03 | -3.3478E-05 | 1.1078E-04 |
| 9 | -5.2109 | -9.3123E-02 | 5.2849E-02 | -8.8602E-03 | 1.5215E-03 | -3.25E-04 | 2.3073E-05 |
| 10 | -26.162 | -1.2474E-01 | 2.4088E-02 | 1.5485E-03 | -1.0023E-03 | 1.994E-04 | -2.0374E-05 |
| 11 | -4.8524 | -6.2489E-02 | 1.8591E-02 | -4.443E-03 | 6.3562E-04 | -4.2279E-05 | 7.4025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.833 | mm | 0.0153 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.091 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
