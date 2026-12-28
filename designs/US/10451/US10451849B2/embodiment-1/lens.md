# Miniature camera lens, 7 elements, 3.91 mm, f/2.15

- lens: US10451849B2/embodiment-1
- source: US10451849B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.91 mm at f/2.15, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.8782 | 0.18 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.0529 | 0.128 | air | 2 in the patent, asphere |
| 4 | 2.302 | 0.486 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 92.7553 | 0.08 | air | 4 in the patent, asphere |
| 6 | 3.1141 | 0.304 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.0935 | 0.433 | air | 6 in the patent, asphere |
| 8 | 7.4165 | 0.43 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.521 | 0.351 | air | 8 in the patent, asphere |
| 10 | -7.8081 | 1.049 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.0201 | 0.02 | air | 10 in the patent, asphere |
| 12 | 9.1109 | 0.227 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 4.8886 | 0.1 | air | 12 in the patent, asphere |
| 14 | 4.6257 | 0.64 | 1.729 / 54.04 | 13 in the patent, element 7, asphere |
| 15 | 1.2367 | 1.154 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.141 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58065 | -3.139E-02 | -3.9353E-03 | 6.3925E-03 | 2.4985E-03 | -8.2761E-03 | 5.089E-03 | 0 |
| 3 | -1.9155 | -1.6241E-02 | -4.7202E-03 | 2.9494E-03 | -3.1796E-04 | -8.1258E-03 | 3.6433E-03 | 0 |
| 4 | -2.7572 | -1.1928E-02 | -3.2577E-02 | -2.8128E-02 | -9.0321E-03 | 3.0583E-03 | -1.5416E-02 | 0 |
| 5 | 0 | -6.8491E-02 | -2.9891E-02 | -1.4301E-02 | -5.1874E-03 | 2.4872E-03 | 1.9787E-03 | -2.3217E-03 |
| 6 | 0 | -5.3283E-04 | 6.5571E-03 | 3.4846E-03 | 3.0371E-04 | 5.9385E-03 | 2.9116E-03 | -1.5925E-03 |
| 7 | 0 | -1.8727E-03 | 9.2362E-03 | 5.0383E-03 | -3.3228E-03 | -6.0808E-03 | 1.786E-03 | 4.3974E-03 |
| 8 | -4.2084 | -1.098E-01 | -1.5205E-02 | -8.7272E-03 | 9.6686E-03 | -2.7435E-03 | 5.1447E-03 | -5.5125E-03 |
| 9 | 8.6813 | -7.3668E-02 | -6.6205E-03 | 2.1845E-03 | 2.3006E-04 | -3.955E-04 | 0 | 0 |
| 10 | -11.845 | 5.1046E-03 | 1.8088E-02 | -7.4614E-03 | -7.7273E-05 | 4.2536E-04 | 0 | 0 |
| 11 | -3.0829 | -5.9722E-02 | 2.0395E-02 | -1.8119E-03 | 5.8187E-04 | 0 | 0 | 0 |
| 12 | 6.1107 | -2.7938E-02 | 1.8261E-03 | 1.7122E-04 | -1.0516E-05 | 0 | 0 | 0 |
| 13 | -0.48458 | -1.7977E-03 | -2.9388E-04 | -3.1162E-05 | 1.5995E-06 | 0 | 0 | 0 |
| 14 | -3.81 | -1.9877E-03 | -4.7599E-06 | 4.0631E-06 | 2.491E-06 | 0 | 0 | 0 |
| 15 | -5.8663 | -1.2068E-02 | 1.8564E-03 | -1.8986E-04 | 9.1068E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.585 | mm | 0.0927 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.313 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 138.956 | mm | 1.11 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.183 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.073 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -20.021 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.507 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.99 | mm | 0.0598 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -11.689), `f_element3` (calculated 141.376),
  `f_element4` (calculated -18.3444): the high-dispersion element comes out about 1% stronger than
  printed, as if the patent computed it at another wavelength (about 555 nm) than the d-line index.
