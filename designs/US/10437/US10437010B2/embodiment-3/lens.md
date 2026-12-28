# Miniature camera lens, 7 elements, 3.872 mm, f/2.15

- lens: US10437010B2/embodiment-3
- source: US10437010B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.872
- f_number: 2.15
- half_field_deg: 37.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.872 mm at f/2.15, with a half field of
37.48 degrees.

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
- Half field: 37.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | air | stop in the patent, stop |
| 2 | -45.319 | 0.22 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | 10.923 | 0.025 | air | 2 in the patent, asphere |
| 4 | 1.886 | 0.55 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -13.742 | 0.695 | air | 4 in the patent, asphere |
| 6 | 14.866 | 0.22 | 1.6355 / 23.97 | 5 in the patent, element 3, asphere |
| 7 | 5.266 | 0.186 | air | 6 in the patent, asphere |
| 8 | -9.125 | 0.31 | 1.6447 / 22.48 | 7 in the patent, element 4, asphere |
| 9 | 26.534 | 0.303 | air | 8 in the patent, asphere |
| 10 | -2.508 | 0.478 | 1.882 / 37.22 | 9 in the patent, element 5, asphere |
| 11 | -1.143 | 0.03 | air | 10 in the patent, asphere |
| 12 | 11.045 | 0.633 | 1.755 / 51.16 | 11 in the patent, element 6, asphere |
| 13 | 3.58 | 0.06 | air | 12 in the patent, asphere |
| 14 | 3.442 | 0.253 | 1.6713 / 19.24 | 13 in the patent, element 7, asphere |
| 15 | 1.435 | 0.84 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.7548E-02 | -2.3448E-02 | 1.0205E-02 | -2.3478E-02 | 5.6195E-02 | -4.2867E-02 | 8.0092E-03 |
| 3 | 0 | -2.3752E-02 | -6.5048E-02 | 7.0441E-02 | 6.3561E-03 | -7.5997E-02 | 5.8355E-02 | -1.4704E-02 |
| 4 | -0.10868 | -1.7158E-02 | -5.6437E-02 | 9.6476E-02 | -5.0565E-02 | -7.6925E-02 | 1.0856E-01 | -4.8518E-02 |
| 5 | 47.177 | -2.9402E-02 | 6.9083E-02 | -1.6374E-01 | 1.2946E-01 | 2.0984E-02 | -9.4133E-02 | 3.2208E-02 |
| 6 | -72.139 | -1.3E-01 | -3.1952E-02 | 4.279E-02 | -9.4302E-03 | -3.9147E-04 | 4.7837E-03 | -4.5536E-04 |
| 7 | 0 | -5.223E-02 | -7.6236E-03 | 2.2773E-02 | 1.4733E-03 | -6.4262E-03 | -3.0394E-03 | 2.8641E-03 |
| 8 | 0 | -2.3997E-02 | 4.4991E-02 | 2.7284E-03 | -1.7846E-02 | 4.2878E-03 | 1.4306E-03 | -8.0991E-04 |
| 9 | -133.51 | -7.1991E-02 | 3.0577E-02 | -1.7348E-02 | 7.4339E-03 | -6.2193E-04 | -1.4477E-03 | 8.1882E-04 |
| 10 | 0.50733 | 2.1092E-02 | 1.6212E-02 | -3.4661E-03 | -2.6348E-03 | -5.0256E-04 | 7.075E-04 | -6.4409E-05 |
| 11 | -3.5054 | -6.2077E-02 | 4.351E-02 | -4.175E-03 | -5.3783E-05 | -2.3084E-04 | -7.8146E-05 | 3.7129E-06 |
| 12 | 0 | -5.9753E-03 | -1.516E-03 | 1.0383E-04 | 4.528E-05 | -3.9643E-06 | -1.7376E-06 | 3.8415E-08 |
| 13 | -47.06 | -9.7033E-03 | -7.4494E-04 | -1.5592E-04 | -3.499E-05 | 1.2774E-05 | 3.4343E-07 | -2.7074E-07 |
| 14 | -4.3462 | -3.9856E-02 | 3.9889E-03 | -7.5449E-05 | 3.1374E-05 | 5.0762E-08 | -1.1556E-06 | 5.8149E-08 |
| 15 | -6.7242 | -2.9155E-02 | 3.9612E-03 | -1.0274E-04 | -1.0538E-05 | 7.1505E-07 | 3.5649E-08 | -1.8378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.872 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.171 | mm | 0.105 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.127 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.85 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.412 | mm | 0.0833 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.033 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.257 | mm | 0.0581 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.828 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.475 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -13.2888), `f_element4` (calculated -10.4962),
  `f_element7` (calculated -3.86158): the high-dispersion element comes out about 1% stronger than
  printed, as if the patent computed it at another wavelength (about 555 nm) than the d-line index.
