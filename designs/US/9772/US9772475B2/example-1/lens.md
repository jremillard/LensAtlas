# Miniature camera lens, 7 elements, 6.37 mm, f/2.1

- lens: US9772475B2/example-1
- source: US9772475B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.37
- f_number: 2.1
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.37 mm at f/2.1, with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.938 | 0.664 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -39.287 | 0.043 | air | stop, asphere |
| 3 | -20.392 | 0.249 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 27.375 | 0.03 | air | asphere |
| 5 | 12.783 | 0.454 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 87.942 | 1.321 | air | asphere |
| 7 | -2.706 | 0.29 | 1.6355 / 23.9 | element 4, asphere |
| 8 | -4.241 | 0.039 | air | asphere |
| 9 | 5.324 | 0.804 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 8.893 | 0.458 | air | asphere |
| 11 | 3.023 | 0.87 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 6.139 | 0.948 | air | asphere |
| 13 | 3.899 | 0.846 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 1.926 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.524E-03 | -3.649E-03 | -1.721E-04 | 5.316E-05 | -1.331E-05 | -5.864E-06 | 1.745E-06 |
| 2 | 0 | 1.733E-02 | -4.592E-02 | 2.795E-02 | -8.522E-03 | 1.216E-03 | -6.72E-05 | 3.155E-06 |
| 3 | 0 | 5.529E-02 | -6.343E-02 | 3.238E-02 | -8.938E-03 | 1.114E-03 | 8.147E-06 | -9.325E-06 |
| 4 | 0 | 5.1E-02 | -4.564E-02 | 1.684E-02 | -3.284E-03 | 3.997E-05 | 1.961E-04 | -3.99E-05 |
| 5 | 0 | 1.637E-02 | -1.257E-02 | 7.554E-03 | -9.676E-04 | -1.287E-05 | -2.479E-05 | 5.859E-06 |
| 6 | 0 | -8.571E-03 | 2.437E-03 | 3.153E-03 | -9.565E-04 | 5.912E-06 | 1.579E-05 | -1.306E-06 |
| 7 | 0 | -1.729E-02 | 4.024E-03 | 2.953E-03 | -8.843E-04 | -7.623E-05 | 1.622E-05 | 4.166E-08 |
| 8 | 0 | -2.763E-02 | 8.731E-03 | -4.653E-04 | 3.822E-04 | -1.862E-04 | 7.797E-06 | 3.073E-06 |
| 9 | 0 | -1.238E-02 | 5.084E-04 | -2.256E-05 | -3.302E-06 | -9.424E-06 | 1.855E-06 | -3.141E-07 |
| 10 | 0 | -1.407E-02 | -1.314E-03 | 1.46E-04 | 1.88E-07 | 4.684E-07 | -6.436E-07 | -1.461E-08 |
| 11 | 0 | -1.483E-02 | -1.411E-03 | -6.919E-06 | -1.842E-05 | 4.691E-07 | 3.865E-07 | -3.283E-08 |
| 12 | 0 | 7.722E-03 | -3.831E-03 | 3.406E-04 | -7.814E-06 | -2.073E-07 | -1.517E-08 | 1.388E-09 |
| 13 | 0 | -6.169E-02 | 5.589E-03 | -1.484E-04 | -2.147E-06 | -8.704E-08 | 1.393E-08 | -4.18E-10 |
| 14 | -3.763 | -2.616E-02 | 3.3E-03 | -2.298E-04 | 6.135E-06 | 1.552E-07 | -1.233E-08 | 2.098E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.37 | mm | 0.0255 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.732 | mm | 0.0539 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.353 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.92 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.7 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.008 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.154 | mm | 0.0812 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.371 | mm | 0.067 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.5 deg | 4.71 | mm | 0.0942 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 4.80544): the printed height is that without distortion.
