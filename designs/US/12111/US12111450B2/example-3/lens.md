# Wide-angle lens, 7 elements, 1.5 mm

- lens: US12111450B2/example-3
- source: US12111450B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: not given
- half_field_deg: 65
- wavelength_um: 0.555
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly". It has
7 elements and 14 aspheric surfaces. The focal length is 1.5 mm, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1114 | 0.16 | 1.546 / 56.09 | element 1, asphere |
| 2 | 0.8314 | 0.595 | air | asphere |
| 3 | 2.0476 | 0.4248 | 1.677 / 19.24 | element 2, asphere |
| 4 | 12959.0528 | 0.1 | air | asphere |
| 5 | -2.4647 | 0.4348 | 1.537 / 55.71 | element 3, asphere |
| 6 | 2.7232 | 0.1 | air | asphere |
| 7 | infinity | 0.0155 | air | stop in the patent, stop |
| 8 | 2.5016 | 0.9563 | 1.546 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -0.9455 | 0.1 | air | 8 in the patent, asphere |
| 10 | -0.6967 | 0.16 | 1.677 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.4001 | 0.402 | air | 10 in the patent, asphere |
| 12 | 3.3981 | 1.1489 | 1.537 / 55.71 | 11 in the patent, element 6, asphere |
| 13 | -2.0917 | 1.4789 | air | 12 in the patent, asphere |
| 14 | 2.6621 | 0.3032 | 1.537 / 55.71 | 13 in the patent, element 7, asphere |
| 15 | 5.6443 | 0.4034 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.518 / 64.17 | 15 in the patent |
| 17 | infinity | 0.24 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.6401E-02 | -5.6701E-03 | 2.1183E-03 | -2.4938E-04 | 1.3966E-05 | -3.3916E-07 | 0 |
| 2 | -1 | 1.7277E-01 | 5.4028E-02 | 1.9715E-02 | 8.9807E-03 | 4.5094E-03 | 2.4025E-03 | 1.3436E-03 |
| 3 | 0 | -1.1818E-02 | 7.0694E-03 | -2.8839E-03 | 2.3722E-03 | -6.0169E-04 | -9.1762E-05 | 1.1055E-04 |
| 4 | 0 | -3.0801E-03 | -1.3022E-03 | -2.4398E-04 | 5.4533E-04 | -2.521E-04 | 2.0799E-05 | 1.1174E-05 |
| 5 | 0 | 5.2214E-02 | -5.0236E-03 | 6.3679E-04 | -4.0014E-04 | -3.5943E-05 | 1.9224E-04 | -5.4931E-05 |
| 6 | 0 | 2.2613E-02 | 4.2404E-04 | -3.8586E-04 | -3.4678E-04 | 1.2441E-05 | 5.875E-05 | 2.9897E-05 |
| 8 | 0 | 2.2473E-02 | 3.1429E-03 | 6.7702E-05 | -1.1291E-03 | 2.7366E-04 | 3.2019E-04 | -2.9148E-04 |
| 9 | 0 | -1.2158E-01 | -5.1556E-02 | -2.9893E-02 | -2.2311E-02 | -1.7242E-02 | -1.2388E-02 | -9.2349E-03 |
| 10 | -1 | -1.5088E-02 | -3.0028E-02 | -1.8294E-03 | -7.9975E-05 | -3.4219E-04 | 1.7051E-04 | -1.2734E-04 |
| 11 | 0 | 2.2644E-01 | -3.385E-02 | 6.5749E-03 | -7.3784E-04 | -2.3282E-04 | 2.4961E-04 | -1.7144E-04 |
| 12 | 0 | -1.5047E-01 | 2.712E-02 | -3.7704E-03 | 1.5554E-03 | -6.3648E-04 | 2.7761E-04 | -1.2355E-04 |
| 13 | 0 | -3.315E-02 | 3.1531E-02 | 1.8328E-03 | 1.1493E-03 | 4.2408E-05 | -2.5681E-05 | 2.3585E-05 |
| 14 | 0 | -1.2198E+00 | 1.4785E-01 | 2.3756E-02 | -3.6323E-02 | 1.8074E-02 | -3.4956E-03 | -9.8476E-04 |
| 15 | 0 | -7.5775E-01 | -1.2115E-01 | 1.2068E-01 | -5.6141E-02 | 2.639E-02 | -8.2236E-03 | 1.65E-03 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 7.563E-04 | 4.3188E-04 | 2.4333E-04 | 1.3614E-04 | 7.1704E-05 | 3.5672E-05 | 1.1823E-05 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 4.0675E-05 | 1.2897E-04 | -9.7627E-05 | -3.7269E-05 | 4.0786E-05 | 0 | 0 |
| 9 | -6.709E-03 | -4.8665E-03 | -3.2961E-03 | -1.633E-03 | 0 | 0 | 0 |
| 10 | -2.0006E-05 | 2.5046E-05 | 4.5683E-06 | 1.425E-06 | 9.5334E-07 | 0 | 0 |
| 11 | 1.1552E-04 | -5.9795E-05 | -2.7617E-06 | 1.4287E-05 | 2.2036E-07 | -5.5568E-07 | -1.7705E-06 |
| 12 | 6.0199E-05 | -1.2529E-05 | 2.2725E-06 | -4.3426E-06 | 0 | 0 | 0 |
| 13 | -2.396E-05 | 7.2531E-07 | -3.0714E-06 | 3.6861E-06 | -2.6297E-07 | 0 | 0 |
| 14 | 8.8626E-04 | -5.1881E-04 | 7.5988E-05 | -3.2417E-05 | -2.5661E-05 | -5.3085E-05 | 0 |
| 15 | -1.095E-03 | -4.8943E-04 | 4.614E-04 | -2.4812E-04 | 2.2445E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.39 | mm | 0.0111 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.07 | mm | 0.0726 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there. Rays
  that enter at more than 32.9 degrees are totally reflected at surface 15. No single misprint was
  found that explains it, so the table stays as printed.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
