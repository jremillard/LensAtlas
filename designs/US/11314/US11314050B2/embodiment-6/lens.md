# Miniature camera lens, 8 elements, 5.18 mm, f/1.4

- lens: US11314050B2/embodiment-6
- source: US11314050B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 1.4
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 5.18 mm at f/1.4, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.529 | air | stop |
| 2 | 3.764 | 0.775 | 1.545 / 56.1 | element 1, asphere |
| 3 | 68.551 | 0.035 | air | asphere |
| 4 | 2.738 | 0.32 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.086 | 0.471 | air | asphere |
| 6 | infinity | -0.111 | air |  |
| 7 | 4.782 | 0.416 | 1.544 / 56 | element 3, asphere |
| 8 | 5.879 | 0.097 | air | asphere |
| 9 | infinity | 0.182 | air |  |
| 10 | 6.442 | 0.35 | 1.669 / 19.5 | element 4, asphere |
| 11 | 5.588 | 0.124 | air | asphere |
| 12 | 25.044 | 1.015 | 1.544 / 56 | element 5, asphere |
| 13 | -3.878 | 0.129 | air | asphere |
| 14 | -1.758 | 0.42 | 1.669 / 19.5 | element 6, asphere |
| 15 | -2.412 | 0.035 | air | asphere |
| 16 | 2.057 | 0.575 | 1.544 / 56 | element 7, asphere |
| 17 | 2.972 | 0.7 | air | asphere |
| 18 | 3.593 | 0.5 | 1.534 / 55.9 | element 8, asphere |
| 19 | 1.83 | 0.8 | air | asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 |  |
| 21 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.40891 | 3.3195E-03 | 2.3048E-04 | 9.2968E-05 | -4.1752E-04 | 2.8403E-04 | -6.6596E-05 | 5.7722E-06 |
| 3 | 0 | 1.1113E-02 | -1.2629E-02 | 6.8236E-03 | -1.4854E-03 | 7.3721E-05 | 2.1025E-05 | -2.7842E-06 |
| 4 | 0 | -3.1787E-02 | -2.3498E-03 | -1.5974E-02 | 1.8235E-02 | -8.5165E-03 | 1.8663E-03 | -1.5903E-04 |
| 5 | 0 | -5.2038E-02 | 7.1476E-03 | -3.1423E-02 | 2.8751E-02 | -1.4138E-02 | 3.7086E-03 | -3.9415E-04 |
| 7 | -12.943 | 7.4506E-04 | 1.7014E-03 | -3.4432E-03 | -6.1897E-03 | 4.3604E-03 | -6.5709E-04 | 0 |
| 8 | -20.093 | -2.9018E-02 | 3.5472E-03 | 1.5803E-02 | -3.1635E-02 | 2.1525E-02 | -6.3492E-03 | 7.1335E-04 |
| 10 | 13.233 | -7.1216E-02 | -1.0634E-02 | 4.3691E-02 | -5.3195E-02 | 3.0481E-02 | -8.4208E-03 | 8.7183E-04 |
| 11 | -2.5167 | -3.9539E-02 | -5.0461E-02 | 9.9711E-02 | -9.0819E-02 | 4.5424E-02 | -1.2662E-02 | 1.8326E-03 |
| 12 | 0.10121 | -8.0866E-03 | -3.5113E-02 | 2.8499E-02 | 9.7406E-03 | -3.2342E-02 | 2.2513E-02 | -7.4694E-03 |
| 13 | -0.89563 | -2.3398E-02 | 1.3687E-03 | -6.4786E-02 | 1.1358E-01 | -8.5813E-02 | 3.508E-02 | -8.1304E-03 |
| 14 | -0.85916 | 8.7465E-02 | -8.0707E-02 | 3.1387E-02 | 2.714E-02 | -3.5137E-02 | 1.6729E-02 | -4.1734E-03 |
| 15 | 0 | 3.416E-02 | -3.9157E-02 | 5.1769E-02 | -3.9031E-02 | 1.8658E-02 | -5.5982E-03 | 1.0194E-03 |
| 16 | -1.2443 | -3.7578E-02 | 2.0103E-03 | -6.4992E-03 | 5.2574E-03 | -2.5081E-03 | 7.4977E-04 | -1.3611E-04 |
| 17 | -4.1178 | 4.8746E-02 | -4.965E-02 | 2.1366E-02 | -6.5848E-03 | 1.4491E-03 | -2.1962E-04 | 2.1496E-05 |
| 18 | -4.4446 | -1.0795E-01 | 2.5107E-02 | -4.8027E-03 | 1.071E-03 | -1.8713E-04 | 2.0772E-05 | -1.384E-06 |
| 19 | -0.90845 | -1.3566E-01 | 4.3019E-02 | -1.1804E-02 | 2.3715E-03 | -3.146E-04 | 2.6461E-05 | -1.3558E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -1.0704E-04 | 0 |
| 12 | 1.2358E-03 | -8.2057E-05 |
| 13 | 1.0077E-03 | -5.1815E-05 |
| 14 | 5.4359E-04 | -2.9299E-05 |
| 15 | -1.0275E-04 | 4.3939E-06 |
| 16 | 1.3422E-05 | -5.4142E-07 |
| 17 | -1.2053E-06 | 2.9095E-08 |
| 18 | 5.0918E-08 | -7.9904E-10 |
| 19 | 3.8661E-08 | -4.7173E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.28 | mm | 0.0582 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.48 | mm | 0.132 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.54 | mm | 0.332 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -75.39 | mm | 0.603 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.25 | mm | 0.05 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.05 | mm | 0.104 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.05 | mm | 0.0804 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
