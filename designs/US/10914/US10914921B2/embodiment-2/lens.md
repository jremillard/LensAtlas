# Miniature camera lens, 6 elements, 4.174 mm, f/2.2

- lens: US10914921B2/embodiment-2
- source: US10914921B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.174
- f_number: 2.2
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.174 mm at f/2.2, with a half field of
43.3 degrees.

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
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.029 | 0.514 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 62.172 | 0.037 | air | 2 in the patent, asphere |
| 4 | 5.24 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.079 | 0.36 | air | 4 in the patent, asphere |
| 6 | -7.143 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -18.194 | 0.138 | air | 6 in the patent, asphere |
| 8 | 14.367 | 0.549 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | 20.081 | 0.473 | air | 8 in the patent, asphere |
| 10 | 6.575 | 0.747 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.919 | 0.827 | air | 10 in the patent, asphere |
| 12 | -1.757 | 0.265 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 7.574 | 0.12 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.012006 | -3.497E-03 | 5.1692E-03 | -2.7985E-02 | 9.8246E-03 | 7.2165E-03 | -1.1712E-02 | 0 |
| 3 | 0 | 8.0358E-03 | -3.4278E-02 | 4.6602E-04 | 2.1293E-03 | -4.6736E-04 | -6.4873E-03 | 1.5516E-03 |
| 4 | 1.2638 | -8.8117E-03 | -2.0404E-02 | 9.8613E-03 | 7.5423E-03 | -1.7573E-03 | -1.5888E-03 | 8.1622E-04 |
| 5 | -0.47891 | -2.9926E-02 | -8.1017E-03 | -1.0504E-02 | -3.5001E-03 | 1.4912E-03 | 2.1957E-03 | -5.2858E-03 |
| 6 | 11.409 | -1.7915E-02 | -2.5874E-02 | -1.2351E-02 | -6.3838E-03 | -4.6008E-03 | -1.2412E-03 | 2.1827E-03 |
| 7 | 46.805 | -9.3181E-03 | 1.4818E-02 | 8.1113E-03 | 5.8236E-04 | 1.8236E-04 | -7.7614E-05 | -2.6547E-05 |
| 8 | -211.98 | -9.7002E-02 | 3.9536E-02 | -2.4091E-03 | 4.7644E-05 | 1.2045E-03 | -9.1181E-05 | -3.0584E-04 |
| 9 | -331.59 | -1.062E-01 | 9.7779E-03 | -4.3593E-03 | 1.1878E-03 | -7.0723E-04 | 2.5565E-05 | 1.8426E-04 |
| 10 | -18.502 | -2.5244E-02 | 4.1492E-03 | -3.2976E-03 | 1.9078E-04 | -9.6814E-06 | 5.7537E-06 | 1.1619E-06 |
| 11 | -0.47907 | 4.8796E-02 | 2.2871E-03 | -1.733E-03 | 2.1211E-04 | 2.3216E-05 | -6.5303E-06 | 3.9098E-07 |
| 12 | -4.8461 | -3.5841E-02 | 6.7676E-03 | 1.3398E-04 | -6.147E-05 | -4.4054E-06 | 8.1618E-07 | -2.0671E-08 |
| 13 | 4.3821 | -3.2287E-02 | 3.7379E-03 | -2.7684E-04 | 2.7675E-06 | -3.9083E-06 | 8.5122E-07 | -4.5867E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.174 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
