# Miniature camera lens, 7 elements, 3.805 mm, f/2.2

- lens: US10578836B2/embodiment-3
- source: US10578836B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.2
- half_field_deg: 38.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.805 mm at f/2.2, with a half field of
38.39 degrees.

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
- Half field: 38.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop in the patent, stop |
| 2 | 33.3483 | 0.21 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 11.1244 | 0.027 | air | 2 in the patent, asphere |
| 4 | 2.6835 | 0.56 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -5.7817 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.9004 | 0.244 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.4514 | 0.514 | air | 6 in the patent, asphere |
| 8 | 8.9907 | 0.292 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 5.2087 | 0.14 | air | 8 in the patent, asphere |
| 10 | -4.7215 | 1.41 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.747 | 0.03 | air | 10 in the patent, asphere |
| 12 | -3.0793 | 0.283 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | -11.5086 | 0.03 | air | 12 in the patent, asphere |
| 14 | 5.4464 | 0.5 | 1.883 / 40.81 | 13 in the patent, element 7, asphere |
| 15 | 1.0689 | 0.547 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 42.411 | -1.3816E-01 | 5.3151E-02 | -2.2368E-02 | 1.1386E-02 | 6.1229E-02 | -1.0285E-01 | 4.8712E-02 |
| 3 | -71.652 | -2.1156E-01 | 1.9728E-01 | -2.4663E-01 | 3.995E-01 | -4.237E-01 | 2.4115E-01 | -5.449E-02 |
| 4 | -8.4296 | -2.3617E-03 | 2.8581E-02 | -3.589E-02 | 3.6074E-03 | -9.6841E-03 | 2.3571E-02 | -1.5627E-02 |
| 5 | -85.89 | -1.3997E-02 | -2.2212E-01 | 3.7084E-01 | -3.743E-01 | 2.3326E-01 | -8.2456E-02 | 8.9766E-03 |
| 6 | 0 | -8.0914E-02 | -1.9332E-01 | 4.0965E-01 | -4.4557E-01 | 3.5705E-01 | -1.8496E-01 | 4.119E-02 |
| 7 | 0 | -1.2243E-01 | -7.1122E-03 | 3.6498E-02 | -5.5919E-02 | 8.3286E-02 | -6.9366E-02 | 1.9581E-02 |
| 8 | 15.819 | -1.6288E-01 | -8.8923E-03 | -2.5591E-02 | 1.1602E-02 | 2.2721E-02 | -1.4925E-02 | 2.7911E-03 |
| 9 | 7.5383 | -1.1788E-01 | 1.1221E-02 | 3.8186E-03 | 2.8464E-03 | 3.2434E-03 | -9.1107E-04 | -2.283E-04 |
| 10 | 4.3162 | 1.6855E-02 | 2.2227E-02 | -8.1937E-03 | -1.1241E-04 | 1.3318E-03 | 3.1606E-04 | -2.7528E-04 |
| 11 | -3.4227 | -6.8184E-02 | 2.3198E-02 | -2.0283E-03 | -3.5227E-04 | -1.8434E-05 | 4.0504E-05 | 2.064E-05 |
| 12 | -41.241 | -4.4564E-02 | -2.3789E-03 | 1.3443E-04 | -3.0054E-04 | 1.7939E-06 | -1.7494E-06 | 8.4027E-06 |
| 13 | 25.727 | 2.3958E-02 | -8.5484E-03 | -1.5576E-04 | 1.3219E-04 | 2.1606E-05 | -8.0512E-07 | -6.0999E-07 |
| 14 | -41.017 | 1.3155E-03 | -1.1562E-03 | -9.108E-05 | 8.087E-06 | 2.7394E-06 | 2.8372E-07 | -6.6853E-08 |
| 15 | -8.4323 | -1.8128E-02 | 2.9487E-03 | -2.7804E-04 | -7.6454E-07 | 6.4159E-07 | 1.3139E-07 | -8.8333E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.731 | mm | 0.198 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.435 | mm | 0.0275 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.944 | mm | 0.24 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.864 | mm | 0.151 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.923 | mm | 0.0634 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.585 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.39 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -24.9612), `f_element4` (calculated -19.0356): the
  patent's table of focal lengths is about 1% off the value from the element's own radii, thickness
  and index.
