# Miniature camera lens, 8 elements, 7.79 mm, f/2.3

- lens: US11460675B2/example-1
- source: US11460675B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.79
- f_number: 2.3
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 8
elements and 16 aspheric surfaces. The focal length is 7.79 mm at f/2.3, with a half field of 36.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.657 | air |  |
| 2 | 2.525 | 0.722 | 1.5445 / 56.4 | element 1, asphere |
| 3 | 7.235 | 0.053 | air | asphere |
| 4 | 3.637 | 0.249 | 1.6707 / 19.2 | element 2, asphere |
| 5 | 2.696 | 0.166 | air | asphere |
| 6 | 7.756 | 0.649 | 1.5445 / 56.4 | element 3, asphere |
| 7 | 15.075 | 0.401 | air | asphere |
| 8 | 34.51 | 0.368 | 1.5445 / 56.4 | element 4, asphere |
| 9 | 92.127 | 1.153 | air | asphere |
| 10 | -4.201 | 0.39 | 1.6707 / 19.2 | element 5, asphere |
| 11 | -4.104 | 0.01 | air | asphere |
| 12 | -6.28 | 0.476 | 1.5348 / 55.7 | element 6, asphere |
| 13 | -94.242 | 0.114 | air | asphere |
| 14 | 3.147 | 0.432 | 1.5348 / 55.7 | element 7, asphere |
| 15 | 3.979 | 0.496 | air | asphere |
| 16 | 2.554 | 0.692 | 1.5348 / 55.7 | element 8, asphere |
| 17 | 2.058 | 0.4 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6427 | 3.47E-03 | 5.278E-03 | -4.777E-05 | -6.501E-03 | 8.264E-03 | -4.945E-03 | 1.615E-03 |
| 3 | 0 | -2.198E-02 | 4.677E-02 | -3.543E-02 | 8.898E-03 | 8.257E-03 | -8.52E-03 | 3.503E-03 |
| 4 | -1.244 | -4.584E-02 | 5.237E-02 | -4.23E-02 | 1.407E-02 | 6.559E-03 | -8.389E-03 | 3.5E-03 |
| 5 | -2.929 | -5.263E-03 | 1.572E-02 | -3.369E-02 | 5.846E-02 | -6.357E-02 | 4.277E-02 | -1.698E-02 |
| 6 | 0 | 2.007E-02 | -1.691E-02 | 3.026E-02 | -2.197E-02 | 3.313E-03 | 6.611E-03 | -4.783E-03 |
| 7 | 0 | -9.613E-03 | 2.763E-02 | -5.736E-02 | 7.226E-02 | -5.14E-02 | 1.908E-02 | -2.166E-03 |
| 8 | 0 | -4.623E-02 | 1.852E-03 | -1.178E-02 | 1.435E-02 | -9.408E-03 | 1.189E-03 | 2.114E-03 |
| 9 | 0 | -4.072E-02 | 9.772E-03 | -8.858E-03 | -6.631E-03 | 1.91E-02 | -1.664E-02 | 7.49E-03 |
| 10 | 0 | -8.503E-02 | 4.128E-02 | -1.838E-02 | -1.121E-03 | 6.95E-03 | -4.01E-03 | 1.009E-03 |
| 11 | 0 | -7.198E-02 | 4.719E-02 | -2.654E-02 | 4.915E-03 | 3.377E-03 | -2.488E-03 | 6.953E-04 |
| 12 | 0 | 4.102E-02 | -6.959E-04 | -1.361E-02 | 8.036E-03 | -2.654E-03 | 5.705E-04 | -8.147E-05 |
| 13 | 0 | -7.224E-03 | 1.635E-02 | -9.934E-03 | 2.415E-03 | -2.295E-04 | -1.646E-05 | 6.112E-06 |
| 14 | -1.109 | -2.9E-02 | 1.039E-02 | -6.615E-03 | 2.216E-03 | -4.587E-04 | 5.899E-05 | -4.487E-06 |
| 15 | 0 | -5.256E-03 | -2.2E-03 | -1.527E-03 | 7.353E-04 | -1.544E-04 | 1.814E-05 | -1.209E-06 |
| 16 | -1.275 | -1.006E-01 | 3.089E-02 | -7.606E-03 | 1.256E-03 | -1.31E-04 | 8.551E-06 | -3.398E-07 |
| 17 | -4.853 | -4.815E-02 | 1.257E-02 | -2.652E-03 | 3.708E-04 | -3.273E-05 | 1.819E-06 | -6.213E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.744E-04 | 1.848E-05 |
| 3 | -7.274E-04 | 6.203E-05 |
| 4 | -7.015E-04 | 5.736E-05 |
| 5 | 3.635E-03 | -3.197E-04 |
| 6 | 1.317E-03 | -1.333E-04 |
| 7 | -6.619E-04 | 1.666E-04 |
| 8 | -1.168E-03 | 1.897E-04 |
| 9 | -1.749E-03 | 1.69E-04 |
| 10 | -1.015E-04 | 7.992E-07 |
| 11 | -9.305E-05 | 4.947E-06 |
| 12 | 6.843E-06 | -2.416E-07 |
| 13 | -5.523E-07 | 1.771E-08 |
| 14 | 1.837E-07 | -3.118E-09 |
| 15 | 4.266E-08 | -6.204E-10 |
| 16 | 7.548E-09 | -7.217E-11 |
| 17 | 1.195E-09 | -9.91E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.79 | mm | 0.0312 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.7 deg | 5.8 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
