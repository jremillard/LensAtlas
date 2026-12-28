# Miniature camera lens, 6 elements, 4.326 mm, f/2.2

- lens: US10281680B1/embodiment-3
- source: US10281680B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.326
- f_number: 2.2
- half_field_deg: 42.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.326 mm at f/2.2, with a half field of
42.12 degrees.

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
- Half field: 42.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop in the patent, stop |
| 2 | 1.665 | 0.555 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 16.667 | 0.053 | air | 2 in the patent, asphere |
| 4 | 7.396 | 0.246 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.863 | 0.482 | air | 4 in the patent, asphere |
| 6 | -9.823 | 0.316 | 1.741 / 52.64 | 5 in the patent, element 3, asphere |
| 7 | -4.656 | 0.386 | air | 6 in the patent, asphere |
| 8 | -3.774 | 0.344 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -9.741 | 0.35 | air | 8 in the patent, asphere |
| 10 | 3.568 | 0.629 | 1.741 / 52.64 | 9 in the patent, element 5, asphere |
| 11 | -25.005 | 0.68 | air | 10 in the patent, asphere |
| 12 | -1.383 | 0.353 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -10.77 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2439 | 5.4239E-03 | 4.7214E-03 | -3.6407E-02 | -1.5802E-03 | 1.1236E-02 | 2.2898E-02 | -3.4326E-02 |
| 3 | 161.61 | -1.1048E-01 | 1.1985E-01 | -4.9875E-02 | -5.8433E-02 | 6.5158E-03 | 2.2658E-02 | -1.1371E-02 |
| 4 | 39.206 | -1.3537E-01 | 2.1035E-01 | -6.666E-02 | -4.9869E-02 | -5.5127E-03 | 1.9347E-02 | 3.6507E-03 |
| 5 | 5.1999 | -5.255E-02 | 9.5973E-02 | -1.7502E-02 | 6.3664E-03 | -3.9517E-02 | 4.3282E-02 | -2.0332E-02 |
| 6 | 0 | -9.9971E-02 | -2.7083E-02 | -5.2244E-04 | -2.1621E-02 | 5.1082E-02 | 8.7938E-03 | -9.8751E-03 |
| 7 | -7.3323 | -8.497E-02 | -2.9493E-02 | 4.895E-03 | 1.8257E-02 | -7.8232E-03 | 5.2725E-03 | 9.6109E-04 |
| 8 | -35.719 | -1.0721E-01 | 7.423E-02 | -1.2154E-02 | -1.3581E-03 | 1.5178E-03 | -1.3254E-03 | 2.6965E-04 |
| 9 | -24.188 | -1.1262E-01 | 6.1425E-02 | -2.4971E-03 | -2.3023E-03 | -2.9054E-04 | 1.3133E-04 | 3.5033E-07 |
| 10 | -0.65566 | -6.9395E-02 | 2.0156E-03 | 7.2099E-04 | -8.6957E-04 | 5.9861E-04 | -1.9221E-04 | 2.1537E-05 |
| 11 | 0 | 1.7146E-02 | -2.7614E-02 | 8.9701E-03 | -1.5771E-03 | 1.7204E-04 | -1.5145E-05 | 7.7558E-07 |
| 12 | -1.9995 | 2.1058E-02 | -1.5811E-02 | 5.8107E-03 | -9.9051E-04 | 8.9652E-05 | -4.2304E-06 | 8.3454E-08 |
| 13 | 0.2878 | 6.638E-03 | -7.9469E-03 | 2.6544E-03 | -5.1431E-04 | 5.237E-05 | -2.6821E-06 | 5.9589E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.326 | mm | 0.0173 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.125 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
