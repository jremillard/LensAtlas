# Miniature camera lens, 6 elements, 4.231 mm, f/1.69

- lens: US10935769B2/embodiment-2
- source: US10935769B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.231
- f_number: 1.69
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.231 mm at f/1.69, with a half field
of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.555 | air | stop in the patent, stop |
| 2 | 1.6363 | 0.819 | 1.53 / 62.06 | 1 in the patent, element 1, asphere |
| 3 | 4.6656 | 0.105 | air | 2 in the patent, asphere |
| 4 | 5.388 | 0.248 | 1.671 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.8521 | 0.31 | air | 4 in the patent, asphere |
| 6 | 26.8978 | 0.31 | 1.544 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 68.1478 | 0.228 | air | 6 in the patent, asphere |
| 8 | 6.628 | 0.341 | 1.615 / 25.96 | 7 in the patent, element 4, asphere |
| 9 | 4.1655 | 0.332 | air | 8 in the patent, asphere |
| 10 | 5.6774 | 0.646 | 1.544 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -1.89 | 0.336 | air | 10 in the patent, asphere |
| 12 | -2.9549 | 0.366 | 1.535 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 1.968 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.499 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36024 | 2.8625E-03 | 4.4156E-02 | -1.4745E-01 | 3.2647E-01 | -4.4825E-01 | 3.8445E-01 | -2.0037E-01 |
| 3 | 9.3076 | -7.5233E-02 | 7.1185E-03 | 8.6716E-03 | 2.7685E-02 | -1.0917E-01 | 1.5727E-01 | -1.2754E-01 |
| 4 | 15.319 | -1.1822E-01 | 8.1114E-02 | -2.0176E-01 | 7.5875E-01 | -1.5179E+00 | 1.7598E+00 | -1.2095E+00 |
| 5 | 8.5733 | -6.1395E-02 | -7.6375E-03 | 3.6568E-01 | -1.5009E+00 | 4.0584E+00 | -6.9024E+00 | 7.0436E+00 |
| 6 | -28.986 | -5.2505E-02 | -1.0864E-02 | 1.596E-01 | -1.0167E+00 | 2.8815E+00 | -4.986E+00 | 5.2623E+00 |
| 7 | 99 | -1.1562E-01 | 1.0223E-01 | 1.3519E-01 | -1.2837E+00 | 3.2028E+00 | -4.4544E+00 | 3.6371E+00 |
| 8 | 12.898 | -2.9124E-01 | 3.5855E-01 | -8.0932E-01 | 1.7296E+00 | -2.7149E+00 | 2.7642E+00 | -1.7333E+00 |
| 9 | -21.345 | -2.3089E-01 | 2.2359E-01 | -3.8473E-01 | 5.6647E-01 | -5.7512E-01 | 3.7301E-01 | -1.4334E-01 |
| 10 | -24.85 | 1.0617E-02 | -7.005E-02 | 8.7564E-02 | -8.3494E-02 | 5.1435E-02 | -2.0957E-02 | 5.3523E-03 |
| 11 | -4.9198 | 6.4533E-02 | -9.0273E-02 | 9.4661E-02 | -5.5466E-02 | 1.8028E-02 | -3.3242E-03 | 3.3863E-04 |
| 12 | -0.89422 | -1.8172E-01 | 1.2042E-01 | -5.1361E-02 | 2.1603E-02 | -7.0198E-03 | 1.4618E-03 | -1.8209E-04 |
| 13 | -17.71 | -1.0189E-01 | 5.3766E-02 | -2.0023E-02 | 4.7208E-03 | -6.7875E-04 | 4.3821E-05 | 1.6541E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.7996E-02 | -7.2777E-03 |
| 3 | 5.585E-02 | -1.0178E-02 |
| 4 | 4.603E-01 | -7.4583E-02 |
| 5 | -3.9401E+00 | 9.3384E-01 |
| 6 | -3.1075E+00 | 7.8452E-01 |
| 7 | -1.6307E+00 | 3.1123E-01 |
| 8 | 6.1177E-01 | -9.3543E-02 |
| 9 | 2.9461E-02 | -2.4896E-03 |
| 10 | -7.5183E-04 | 4.3647E-05 |
| 11 | -1.7441E-05 | 3.7016E-07 |
| 12 | 1.2424E-05 | -3.587E-07 |
| 13 | -3.9742E-07 | 1.5489E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.231 | mm | 0.0169 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.335 | mm | 0.0347 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.346 | mm | 0.171 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 81.19 | mm | 0.65 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.117 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.678 | mm | 0.0214 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.145 | mm | 0.0172 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.5 deg | 3.552 | mm | 0.071 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, number of surfaces.
- **Doubtful value** `f_element2` (calculated -21.5354): printed -21.346, table gives -21.54; weak
  element, sensitive to rounding.
