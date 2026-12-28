# Miniature camera lens, 6 elements, 3.979 mm, f/1.8

- lens: US9348114B2/table-3
- source: US9348114B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.979
- f_number: 1.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.979 mm at
f/1.8, with a half field of 44 degrees.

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
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.91346 | air | stop |
| 2 | 61.66409 | 0.348619 | 1.64 / 23.3 | element 1, asphere |
| 3 | 121.93 | 0.137262 | air | asphere |
| 4 | -2.8073 | 0.665892 | 1.565 / 58 | element 2, asphere |
| 5 | -2.28211 | 0.05 | air | asphere |
| 6 | 2.96014 | 1.135608 | 1.565 / 58 | element 3, asphere |
| 7 | -7.36673 | 0.05 | air | asphere |
| 8 | 32.66566 | 0.3 | 1.607 / 26.6 | element 4, asphere |
| 9 | 2.54855 | 1.052893 | air | asphere |
| 10 | -15.4403 | 2.059277 | 1.565 / 58 | element 5, asphere |
| 11 | -1.14098 | 0.05 | air | asphere |
| 12 | 2.46606 | 0.453699 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.81173 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.131803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 50 | -5.78684E-02 | -1.02097E-02 | -1.34149E-04 | 1.45882E-03 | -5.67483E-14 | 4.65345E-15 |
| 3 | -50 | -4.27806E-02 | -6.18443E-03 | 3.98794E-03 | -2.46174E-04 | 1.3563E-04 | 1.44456E-15 |
| 4 | -12.365773 | -4.82261E-03 | 9.35531E-03 | -1.39628E-03 | -9.22177E-04 | 3.68874E-04 | 2.24355E-15 |
| 5 | -3.95775 | -2.99783E-02 | 6.89521E-03 | -9.53323E-04 | -3.28974E-04 | -8.54905E-05 | 6.31172E-05 |
| 6 | -8.33189 | -4.23887E-03 | -2.59589E-03 | -4.88929E-04 | 3.59506E-05 | 2.37882E-05 | -2.56359E-06 |
| 7 | 4.690458 | -6.99477E-03 | 1.31989E-03 | -9.73472E-04 | 8.71043E-05 | 1.33557E-05 | -2.82984E-06 |
| 8 | 50 | 2.78708E-03 | 5.99632E-04 | -2.23566E-04 | 8.92104E-06 | 2.35223E-06 | -4.01002E-07 |
| 9 | -3.289915 | 1.06645E-02 | -1.07302E-03 | -7.58087E-05 | 1.81116E-05 | -4.69529E-07 | -1.00662E-07 |
| 10 | 6.09185 | -4.07358E-03 | 1.10866E-03 | 4.43222E-05 | -4.49377E-05 | 1.6699E-05 | -1.49921E-06 |
| 11 | -3.900773 | -1.89347E-02 | 2.16579E-03 | -2.91208E-06 | -2.01903E-05 | -2.24539E-07 | 4.08959E-07 |
| 12 | -50 | -2.86965E-02 | 2.63591E-03 | 4.40978E-04 | -1.92175E-04 | 2.45112E-05 | -1.19747E-06 |
| 13 | -4.723103 | -2.30787E-02 | 3.62195E-03 | -2.29607E-04 | -2.3875E-05 | 3.63292E-06 | -1.29702E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9789 | mm | 0.0159 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 194.49 | mm | 1.56 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.811 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.892 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.571 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.073 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.224 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44 deg | 3.8423 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
