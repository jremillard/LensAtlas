# Wide-angle lens, 6 elements, 1.945 mm, f/2.44

- lens: US10641999B2/table-1
- source: US10641999B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.945
- f_number: 2.44
- half_field_deg: 72.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.945 mm at f/2.44, with a half
field of 72.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.84645 | 0.233 | 1.5352 / 56.12 | element 1, asphere |
| 2 | 4.20768 | 0.273 | air | asphere |
| 3 | -3.29815 | 0.319 | 1.6397 / 23.53 | element 2, asphere |
| 4 | -2.74722 | 0.028 | air | asphere |
| 5 | infinity | 0.02 | air | stop in the patent, stop |
| 6 | 3.77352 | 0.506 | 1.5441 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | -1.17816 | 0.228 | air | 6 in the patent, asphere |
| 8 | -0.85646 | 0.213 | 1.6397 / 23.53 | 7 in the patent, element 4, asphere |
| 9 | -2.92052 | 0.046 | air | 8 in the patent, asphere |
| 10 | -4.54732 | 0.919 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -0.5891 | 0.049 | air | 10 in the patent, asphere |
| 12 | 1.37703 | 0.339 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.48711 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.346 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.49 | 1.2481E-01 | -7.2806E-02 | -5.639E-02 | 1.9862E-02 | 0 | 0 | 0 |
| 2 | 21.949 | 1.8199E-01 | -6.3936E-02 | -3.6258E-01 | -2.8811E-02 | 0 | 0 | 0 |
| 3 | 0 | -2.1713E-02 | -8.1091E-02 | 1.4306E-01 | -2.7134E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.2922E-02 | 2.8919E-01 | -4.4373E-01 | -1.0945E+00 | 0 | 0 | 0 |
| 6 | -51.918 | -9.004E-02 | 1.1746E-01 | -5.0457E+00 | 8.2788E-01 | -1.4275E+00 | -3.7757E+01 | -2.1583E+02 |
| 7 | 2.4193 | -1.6404E-01 | -5.7681E-01 | 5.3171E-01 | 1.967E-01 | 2.4312E+00 | -1.138E+01 | -1.2574E+01 |
| 8 | -0.41139 | -4.442E-01 | -7.6958E-01 | 6.5842E-01 | 3.1991E+00 | 5.2538E-01 | -1.2649E+01 | 1.8446E+01 |
| 9 | 0 | -5.1517E-02 | 7.8239E-02 | -9.6458E-02 | 8.4596E-02 | 0 | 0 | 0 |
| 10 | 0 | 1.1906E-01 | -8.0769E-02 | 1.2369E-02 | 2.3879E-02 | 0 | 0 | 0 |
| 11 | -2.9988 | -2.7288E-01 | 1.042E-01 | 2.9353E-02 | 1.3497E-02 | 8.7496E-03 | 2.995E-03 | -7.1292E-03 |
| 12 | -8.8491 | -1.4107E-01 | 3.897E-03 | 4.0763E-03 | 1.4866E-03 | 1.4684E-04 | -1.8226E-05 | -4.3985E-05 |
| 13 | -3.7452 | -9.8938E-02 | 2.736E-02 | -5.2012E-03 | -2.0446E-04 | 4.3114E-05 | 1.4262E-05 | -2.602E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.945 | mm | 0.00778 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.26 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.973 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.712 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.974 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.624 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.95 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
