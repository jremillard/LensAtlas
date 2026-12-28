# Miniature camera lens, 9 elements, 5.62 mm, f/1.9

- lens: US11016272B2/example-9
- source: US11016272B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.62
- f_number: 1.9
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 9 elements and
18 aspheric surfaces. The focal length is 5.62 mm at f/1.9, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.41 | 0.765 | 1.5443 / 55.9 | element 1, asphere |
| 2 | 9.557 | 0.05 | air | stop, asphere |
| 3 | 3.831 | 0.24 | 1.6707 / 19.2 | element 2, asphere |
| 4 | 2.752 | 0.379 | air | asphere |
| 5 | 12.093 | 0.352 | 1.5443 / 55.9 | element 3, asphere |
| 6 | -407.953 | 0.161 | air | asphere |
| 7 | -32.648 | 0.4 | 1.5443 / 55.9 | element 4, asphere |
| 8 | -8.404 | 0.129 | air | asphere |
| 9 | -7.273 | 0.298 | 1.5443 / 55.9 | element 5, asphere |
| 10 | -11.011 | 0.168 | air | asphere |
| 11 | -3.433 | 0.412 | 1.6707 / 19.2 | element 6, asphere |
| 12 | -4.777 | 0.08 | air | asphere |
| 13 | -34.551 | 0.641 | 1.5443 / 55.9 | element 7, asphere |
| 14 | -4.183 | 0.026 | air | asphere |
| 15 | 5.706 | 0.645 | 1.5443 / 55.9 | element 8, asphere |
| 16 | 6.84 | 0.61 | air | asphere |
| 17 | 826.452 | 0.601 | 1.5443 / 55.9 | element 9, asphere |
| 18 | 2.705 | 0.25 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2138 | 2.437E-03 | -4.046E-04 | 1.772E-03 | -8.446E-04 | 2.477E-04 | 1.026E-05 | -8.781E-06 |
| 2 | 0 | -2.041E-02 | 2.862E-02 | -1.827E-02 | 7.056E-03 | -1.221E-03 | -9.036E-05 | 4.995E-05 |
| 3 | -3.695 | -4.437E-02 | 3.194E-02 | -1.688E-02 | 6.304E-03 | -7.906E-04 | -2.695E-04 | 1.157E-04 |
| 4 | -8.276 | 1.695E-02 | -1.258E-02 | 1.324E-02 | -1.01E-02 | 9.186E-03 | -5.022E-03 | 1.338E-03 |
| 5 | 0 | -1.506E-02 | -9.879E-03 | 5.22E-04 | -3.606E-03 | 2.341E-03 | 1.534E-03 | -1.002E-03 |
| 6 | 0 | -2.466E-02 | -2.492E-02 | 1.184E-02 | -2.937E-03 | 1.566E-03 | 1.699E-03 | -9.831E-04 |
| 7 | 0 | -2.631E-02 | -2.97E-02 | -9.661E-05 | 1.067E-02 | 1.336E-03 | -3.554E-03 | 9.17E-04 |
| 8 | 0 | 8.258E-03 | -5.444E-02 | 4.873E-03 | 3.731E-03 | 2.331E-03 | -2.213E-03 | 5.137E-04 |
| 9 | 0 | 7.014E-03 | -5.507E-02 | 8.574E-03 | -1.823E-03 | 1.028E-03 | 1.813E-03 | -6.291E-04 |
| 10 | 0 | -2.811E-02 | -1.703E-02 | 1.63E-03 | 1.654E-03 | 1.435E-04 | -7.561E-05 | -4.622E-06 |
| 11 | 2.498 | -1.107E-02 | 2.425E-02 | -9.932E-03 | 4.061E-03 | -1.122E-03 | 1.659E-04 | -8.125E-06 |
| 12 | -5.224 | -4.191E-02 | 3.128E-02 | -1.154E-02 | 3.023E-03 | -6.081E-04 | 1.002E-04 | -1.004E-05 |
| 13 | 0 | -8.188E-03 | 1.083E-02 | -6.359E-03 | 1.041E-03 | 1.043E-04 | -8.669E-05 | 1.113E-05 |
| 14 | 0 | 3.091E-02 | -3.652E-03 | 4.085E-04 | -1.955E-04 | 9.988E-06 | 1.876E-06 | 8.842E-09 |
| 15 | 1.715 | -8.358E-03 | -5.354E-04 | -2.437E-03 | 7.278E-04 | -9.71E-05 | 7.374E-06 | -2.555E-07 |
| 16 | 0 | 1.034E-02 | -4.258E-03 | -2.632E-04 | 1.903E-04 | -1.909E-05 | 2.464E-07 | 2.591E-08 |
| 17 | 0 | -5.151E-02 | 1.476E-02 | -2.109E-03 | 2.187E-04 | -1.61E-05 | 5.152E-07 | 2.342E-10 |
| 18 | -5.107 | -4.63E-02 | 1.316E-02 | -2.725E-03 | 3.514E-04 | -2.629E-05 | 1.043E-06 | -1.708E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.62 | mm | 0.0225 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.705 | mm | 0.0456 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.996 | mm | 0.128 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.585 | mm | 0.173 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.671 | mm | 0.165 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -40.506 | mm | 0.324 | printed | TABLE-US-00017 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -20.742 | mm | 0.166 | printed | TABLE-US-00017 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.678 | mm | 0.0694 | printed | TABLE-US-00017 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 52.687 | mm | 0.421 | printed | TABLE-US-00017 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -4.987 | mm | 0.0399 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
