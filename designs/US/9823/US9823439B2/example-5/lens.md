# Miniature camera lens, 5 elements, 4.043 mm, f/2.08

- lens: US9823439B2/example-5
- source: US9823439B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.043
- f_number: 2.08
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.043 mm at f/2.08, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.486 | 0.6 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 6.059 | 0.056 | air | asphere |
| 4 | 18.484 | 0.218 | 1.6499 / 21.53 | element 2, asphere |
| 5 | 4.892 | 0.452 | air | asphere |
| 6 | -14.483 | 0.314 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -11.043 | 0.596 | air | asphere |
| 8 | 12.799 | 0.664 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -2.044 | 0.148 | air | asphere |
| 10 | 8.352 | 0.442 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.084 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.657 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.344 | 4.03E-02 | 4.273E-02 | -8.874E-02 | 7.367E-02 | -3.36E-02 | -2.225E-02 | 0 |
| 3 | 0 | -2.313E-01 | 5.078E-02 | 6.704E-01 | -1.422E+00 | 1.213E+00 | -4.396E-01 | 2.752E-02 |
| 4 | 0 | -2.629E-01 | 3.76E-01 | 3.821E-01 | -1.31E+00 | 1.168E+00 | -2.053E-01 | -1.317E-01 |
| 5 | -26.7 | -4.55E-02 | 4.477E-01 | -9.168E-01 | 2.842E+00 | -5.924E+00 | 6.42E+00 | -2.649E+00 |
| 6 | 0 | -2.439E-01 | 1.796E-01 | -1.084E+00 | 3.617E+00 | -6.383E+00 | 5.705E+00 | -1.914E+00 |
| 7 | 0 | -2.094E-01 | 9.685E-02 | -5.197E-01 | 1.362E+00 | -1.793E+00 | 1.193E+00 | -2.956E-01 |
| 8 | 30.37 | 1.193E-01 | -1.733E-01 | 6.656E-02 | 7.41E-03 | -2.235E-02 | 8.81E-03 | -1.073E-03 |
| 9 | -10.77 | 3.171E-01 | -3.293E-01 | 1.824E-01 | -6.522E-02 | 1.436E-02 | -1.724E-03 | 8.529E-05 |
| 10 | 0 | -7.693E-02 | -4.885E-02 | 4.331E-02 | -1.259E-02 | 1.804E-03 | -1.275E-04 | 3.463E-06 |
| 11 | -6.378 | -9.603E-02 | 3.27E-02 | -9.903E-03 | 2.045E-03 | -2.34E-04 | 1.155E-05 | -7.844E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.043 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
