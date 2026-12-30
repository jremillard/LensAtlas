# Miniature camera lens, 9 elements, 6.878 mm

- lens: US12591111B2/example-4
- source: US12591111B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.878
- f_number: 1.83
- half_field_deg: 37.6
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.878 mm, with a half field
of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.736 | 0.904 | 1.546 / 56 | element 1, asphere |
| 2 | 12.08 | 0.066 | air | asphere |
| 3 | 11.749 | 0.293 | 1.546 / 56 | element 2, asphere |
| 4 | 15.11 | 0.063 | air | asphere |
| 5 | 9.422 | 0.242 | 1.677 / 19.2 | element 3, asphere |
| 6 | 4.734 | 0.465 | air | asphere |
| 7 | -68.855 | 0.31 | 1.546 / 56 | element 4, asphere |
| 8 | -58.708 | 0.274 | air | asphere |
| 9 | 50.719 | 0.4 | 1.667 / 20.4 | element 5, asphere |
| 10 | 18.805 | 0.59 | air | asphere |
| 11 | 10.245 | 0.492 | 1.57 / 37.4 | element 6, asphere |
| 12 | 14.366 | 0.529 | air | asphere |
| 13 | 3.614 | 0.435 | 1.546 / 56 | element 7, asphere |
| 14 | 13.462 | 0.101 | air | asphere |
| 15 | 17 | 0.399 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.313 | 0.772 | air | asphere |
| 17 | 5.898 | 0.501 | 1.546 / 56 | element 9, asphere |
| 18 | 2.015 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.792 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0262 | 3.1733E-03 | 2.5836E-02 | -1.1583E-01 | 3.2161E-01 | -5.7865E-01 | 7.0716E-01 | -6.0544E-01 |
| 2 | 23.9968 | -3.7509E-02 | 1.3285E-01 | -4.1698E-01 | 9.0276E-01 | -1.3391E+00 | 1.3997E+00 | -1.0569E+00 |
| 3 | 24.1656 | -4.6982E-02 | 1.6979E-01 | -5.0926E-01 | 1.0756E+00 | -1.5644E+00 | 1.5925E+00 | -1.1565E+00 |
| 4 | 24.071 | -5.5187E-02 | 2.287E-01 | -7.8043E-01 | 1.9469E+00 | -3.44E+00 | 4.3259E+00 | -3.9249E+00 |
| 5 | 18.8908 | -6.0381E-02 | 2.3011E-01 | -9.0417E-01 | 2.5915E+00 | -5.1796E+00 | 7.3102E+00 | -7.4075E+00 |
| 6 | 2.298 | -1.374E-02 | -4.2895E-02 | 4.1216E-01 | -1.8327E+00 | 5.1999E+00 | -1.0049E+01 | 1.3662E+01 |
| 7 | -94.953 | 6.4629E-04 | -1.3243E-01 | 6.817E-01 | -2.2469E+00 | 4.9716E+00 | -7.6714E+00 | 8.4553E+00 |
| 8 | 94.9983 | -2.8643E-02 | 8.7551E-02 | -4.5513E-01 | 1.518E+00 | -3.4E+00 | 5.2941E+00 | -5.8618E+00 |
| 9 | 24.059 | -5.1567E-02 | 7.6859E-02 | -2.9234E-01 | 7.8933E-01 | -1.5094E+00 | 2.0753E+00 | -2.0822E+00 |
| 10 | -8.4366 | -3.998E-02 | 6.5019E-03 | 3.2143E-02 | -1.1944E-01 | 2.195E-01 | -2.6068E-01 | 2.1437E-01 |
| 11 | -29.5969 | -4.3786E-02 | 2.3434E-02 | -1.201E-02 | 6.0085E-03 | -3.4973E-03 | 1.893E-03 | -7.6924E-04 |
| 12 | -85.9421 | -6.3611E-02 | 1.6891E-02 | 7.3425E-03 | -1.6323E-02 | 1.4113E-02 | -7.7676E-03 | 2.9383E-03 |
| 13 | -4.3972 | -1.2615E-03 | -1.3072E-02 | 1.1117E-02 | -6.6042E-03 | 2.5101E-03 | -6.4136E-04 | 1.1529E-04 |
| 14 | -34.259 | 3.1729E-02 | -1.0923E-02 | 1.1724E-03 | 2.9113E-04 | -2.8258E-04 | 1.1804E-04 | -3.0089E-05 |
| 15 | -41.524 | 2.2537E-02 | 4.27E-03 | -1.1114E-02 | 6.0795E-03 | -1.9749E-03 | 4.3707E-04 | -6.8954E-05 |
| 16 | 11.8947 | 1.9336E-02 | 4.0691E-03 | -8.1301E-03 | 3.672E-03 | -9.677E-04 | 1.7212E-04 | -2.1774E-05 |
| 17 | -78.849 | -6.5175E-02 | 2.0173E-02 | -2.9348E-03 | -3.1139E-04 | 2.5507E-04 | -5.9633E-05 | 8.1302E-06 |
| 18 | -6.9928 | -4.6283E-02 | 1.6971E-02 | -5.3368E-03 | 1.3145E-03 | -2.4743E-04 | 3.4236E-05 | -3.3457E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6957E-01 | -1.6171E-01 | 5.0345E-02 | -1.0886E-02 | 1.554E-03 | -1.3167E-04 | 5.0149E-06 |
| 2 | 5.8531E-01 | -2.3857E-01 | 7.0899E-02 | -1.4964E-02 | 2.127E-03 | -1.8268E-04 | 7.1653E-06 |
| 3 | 6.061E-01 | -2.2937E-01 | 6.1876E-02 | -1.1532E-02 | 1.3974E-03 | -9.7558E-05 | 2.8995E-06 |
| 4 | 2.5938E+00 | -1.2492E+00 | 4.3359E-01 | -1.0554E-01 | 1.7075E-02 | -1.6472E-03 | 7.1607E-05 |
| 5 | 5.4447E+00 | -2.9055E+00 | 1.1136E+00 | -2.9847E-01 | 5.3062E-02 | -5.6167E-03 | 2.6772E-04 |
| 6 | -1.3286E+01 | 9.2813E+00 | -4.6187E+00 | 1.5974E+00 | -3.6484E-01 | 4.9458E-02 | -3.0132E-03 |
| 7 | -6.7375E+00 | 3.8859E+00 | -1.6048E+00 | 4.621E-01 | -8.7981E-02 | 9.9391E-03 | -5.0356E-04 |
| 8 | 4.674E+00 | -2.6901E+00 | 1.1071E+00 | -3.1759E-01 | 6.0312E-02 | -6.813E-03 | 3.4651E-04 |
| 9 | 1.5356E+00 | -8.3074E-01 | 3.2524E-01 | -8.9525E-02 | 1.6404E-02 | -1.7935E-03 | 8.8379E-05 |
| 10 | -1.2539E-01 | 5.2581E-02 | -1.5698E-02 | 3.2584E-03 | -4.4698E-04 | 3.6448E-05 | -1.3384E-06 |
| 11 | 2.1796E-04 | -4.1083E-05 | 4.6508E-06 | -2.1333E-07 | -1.3474E-08 | 2.1196E-09 | -7.5357E-11 |
| 12 | -7.7928E-04 | 1.4538E-04 | -1.8931E-05 | 1.6819E-06 | -9.7089E-08 | 3.2815E-09 | -4.9274E-11 |
| 13 | -1.4908E-05 | 1.3933E-06 | -9.3178E-08 | 4.3417E-09 | -1.3372E-10 | 2.4447E-12 | -2.0075E-14 |
| 14 | 5.0453E-06 | -5.7643E-07 | 4.534E-08 | -2.4229E-09 | 8.4164E-11 | -1.7159E-12 | 1.5588E-14 |
| 15 | 7.9088E-06 | -6.6339E-07 | 4.0404E-08 | -1.7442E-09 | 5.0681E-11 | -8.8985E-13 | 7.1327E-15 |
| 16 | 2.0093E-06 | -1.3703E-07 | 6.928E-09 | -2.5641E-10 | 6.657E-12 | -1.0901E-13 | 8.4526E-16 |
| 17 | -7.3012E-07 | 4.4979E-08 | -1.9168E-09 | 5.562E-11 | -1.0496E-12 | 1.1616E-14 | -5.7216E-17 |
| 18 | 2.2128E-07 | -9.163E-09 | 1.8223E-10 | 1.8734E-12 | -2.0075E-13 | 4.489E-15 | -3.5996E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.878 | mm | 0.0275 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.261 | mm | 0.0501 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 93.827 | mm | 0.751 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.353 | mm | 0.115 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 721.559 | mm | 5.77 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.039 | mm | 0.36 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 60.013 | mm | 0.48 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.904 | mm | 0.0712 | printed | TABLE-US-00010 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -897.221 | mm | 7.18 | printed | TABLE-US-00010 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.869 | mm | 0.047 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- The printed F-number is 1.83, but the aspheric coefficients, printed to 5 digits up to the 30th
  order, lose all accuracy beyond about 1.6 mm from the axis, so the full aperture and the outermost
  field cannot be traced; a smaller aperture is used.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
