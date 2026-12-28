# Miniature camera lens, 8 elements, 8.04 mm, f/1.6

- lens: US10330892B2/example-3
- source: US10330892B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.04
- f_number: 1.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and
16 aspheric surfaces. The focal length is 8.04 mm at f/1.6, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.103 | 1.23 | 1.5443 / 55.86 | element 1, asphere |
| 2 | -27.753 | 0 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 3.369 | 0.309 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 2.381 | 0.929 | air | asphere |
| 6 | -11.32 | 0.646 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -5.835 | 0.05 | air | asphere |
| 8 | 81.765 | 0.51 | 1.6503 / 21.54 | element 4, asphere |
| 9 | 30.782 | 0.05 | air | asphere |
| 10 | 4.661 | 0.449 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 4.79 | 1.077 | air | asphere |
| 12 | -5.899 | 0.652 | 1.5443 / 55.86 | element 6, asphere |
| 13 | -2.951 | 0.1 | air | asphere |
| 14 | -10.761 | 1.333 | 1.6142 / 25.58 | element 7, asphere |
| 15 | -13.519 | 0.429 | air | asphere |
| 16 | 121.143 | 0.6 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 3.27 | 0.34 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.327E-03 | -1.199E-03 | 2.627E-04 | -2.953E-05 | 0 | 0 | 0 |
| 2 | 0 | 2.083E-03 | 7.487E-04 | -2.155E-04 | 7.596E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.974E-02 | 1.139E-02 | -2.023E-03 | 1.416E-04 | 0 | 0 | 0 |
| 5 | 0 | -5.096E-02 | 1.304E-02 | -3.178E-03 | 4.242E-04 | -3.415E-05 | 0 | 0 |
| 6 | 0 | 1.086E-02 | -2.093E-03 | 7.399E-04 | -1.091E-04 | 0 | 0 | 0 |
| 7 | 0 | 2.907E-03 | 7.891E-04 | -2.408E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.442E-02 | 2.008E-03 | -7.997E-04 | 9.894E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.144E-02 | -7.33E-04 | 1.653E-04 | 0 | 0 | 0 | 0 |
| 10 | 0.5757 | -1.515E-02 | -8.9E-04 | 1.139E-04 | 0 | 0 | 0 | 0 |
| 11 | 0.4969 | -1.257E-02 | -3.9E-04 | -5.921E-05 | 0 | 0 | 0 | 0 |
| 12 | 0.336 | -3.038E-03 | 6.876E-04 | -2.187E-04 | 0 | 0 | 0 | 0 |
| 13 | -1.856 | -2.535E-03 | 1.438E-03 | -5.375E-04 | 5.146E-05 | 0 | 0 | 0 |
| 14 | 0 | -5.949E-04 | 1.497E-03 | -1.256E-03 | 2.933E-04 | -3.619E-05 | 1.731E-06 | 0 |
| 15 | 0 | 8.085E-03 | -4.226E-03 | 8.919E-04 | -1.147E-04 | 8.832E-06 | -3.784E-07 | 6.966E-09 |
| 16 | 0 | -2.818E-02 | 1.107E-03 | 3.887E-04 | -5.223E-05 | 2.664E-06 | -5.801E-08 | 3.891E-10 |
| 17 | -7.683 | -2.148E-02 | 2.688E-03 | -2.418E-04 | 1.434E-05 | -4.769E-07 | 6.549E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.04 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -76.21 | mm | 0.61 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 146.22 | mm | 1.17 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.06 | mm | 0.0805 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -105.2 | mm | 0.842 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.0 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
