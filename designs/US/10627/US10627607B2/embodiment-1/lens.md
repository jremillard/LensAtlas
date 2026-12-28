# Wide-angle lens, 8 elements, 2.19 mm, f/2.91

- lens: US10627607B2/embodiment-1
- source: US10627607B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.91
- half_field_deg: 65.97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 8 elements and 16 aspheric surfaces. The focal
length is 2.19 mm at f/2.91, with a half field of 65.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.354 | 1.053 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 4.435 | 3.531 | air | asphere |
| 3 | -6.685 | 2.466 | 1.65038 / 21.52 | element 2, asphere |
| 4 | -12.773 | 0.174 | air | asphere |
| 5 | -12.163 | 1.102 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -6.863 | 0.1 | air | asphere |
| 7 | 2.489 | 1.672 | 1.58916 / 60.62 | element 4, asphere |
| 8 | 22.542 | 0.442 | air | asphere |
| 9 | infinity | 0.243 | air | stop in the patent, stop |
| 10 | 74.86 | 0.867 | 1.5441 / 56.09 | element 5, asphere |
| 11 | -1.78 | 0.032 | air | asphere |
| 12 | -1.603 | 0.351 | 1.65038 / 21.52 | element 6, asphere |
| 13 | -23.738 | 0.202 | air | asphere |
| 14 | 4.814 | 1.161 | 1.5348 / 55.71 | element 7, asphere |
| 15 | -3.102 | 0.05 | air | asphere |
| 16 | 4.076 | 0.608 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 1.395 | 0.38 | air | asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -50 | 4.9075E-03 | -2.4337E-04 | 5.8947E-06 | -7.3743E-08 | 4.1134E-10 |
| 2 | -0.7526 | 6.2251E-03 | 4.2033E-04 | -5.0664E-05 | -7.7521E-07 | 9.7448E-08 |
| 3 | -0.0933 | 2.0702E-04 | 3.064E-05 | 0 | 0 | 0 |
| 4 | -2.2349 | 2.5333E-04 | -1.2369E-05 | 0 | 0 | 0 |
| 5 | 5.1206 | 3.1982E-04 | 1.4825E-05 | 0 | 0 | 0 |
| 6 | -6.7171 | 2.6897E-04 | -9.0331E-05 | 8.5121E-06 | 0 | 0 |
| 7 | -0.1789 | 2.2581E-03 | 1.2438E-04 | -6.0488E-05 | -1.2451E-05 | 0 |
| 8 | 30 | 9.508E-04 | -1.9251E-03 | 3.9541E-04 | -2.5147E-05 | 0 |
| 10 | 0 | -1.6576E-02 | -8.413E-03 | -2.0135E-02 | 2.3319E-02 | 0 |
| 11 | 0.9155 | -9.4017E-03 | -2.1367E-03 | -3.4035E-02 | 1.9877E-02 | 0 |
| 12 | 0.7023 | 3.3154E-02 | -2.1176E-03 | -3.8762E-03 | 1.1644E-02 | 0 |
| 13 | -34.4763 | -2.9331E-02 | 1.7747E-02 | -1.171E-03 | -4.8E-04 | 0 |
| 14 | 0.1725 | -2.7785E-02 | -4.4581E-03 | 1.0923E-03 | -7.7426E-05 | 0 |
| 15 | -38.6336 | 1.7406E-02 | -1.3688E-02 | 1.6565E-03 | -2.2333E-07 | 0 |
| 16 | 0.5652 | -8.2047E-02 | 3.6388E-03 | 1.4591E-03 | -1.3443E-04 | 0 |
| 17 | -6.866 | -2.9415E-02 | 2.7519E-03 | -1.2674E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.93 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.95 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
