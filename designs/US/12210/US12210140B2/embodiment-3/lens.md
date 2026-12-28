# Miniature camera lens, 6 elements, 3.265 mm, f/2.4

- lens: US12210140B2/embodiment-3
- source: US12210140B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.265
- f_number: 2.4
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.265 mm at f/2.4, with a half field of
39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.053 | air | stop in the patent, stop |
| 2 | 2.48 | 0.435 | 1.5422 / 50.38 | 1 in the patent, element 1, asphere |
| 3 | -28.272 | 0.249 | air | 2 in the patent, asphere |
| 4 | 3.818 | 0.3 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.196 | 0.196 | air | 4 in the patent, asphere |
| 6 | 7.106 | 0.642 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | -4.041 | 0.269 | air | 6 in the patent, asphere |
| 8 | -1.205 | 0.304 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -1.715 | 0.064 | air | 8 in the patent, asphere |
| 10 | 3.797 | 0.586 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -6.951 | 0.016 | air | 10 in the patent, asphere |
| 12 | 0.952 | 0.388 | 1.5489 / 46.02 | 11 in the patent, element 6, asphere |
| 13 | 0.627 | 0.355 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.64 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.747 | -4.1227E-02 | 1.6334E-01 | -2.4876E+00 | 1.7353E+01 | -7.6237E+01 | 2.1003E+02 | -3.5397E+02 |
| 3 | 30 | -1.4247E-01 | 2.6273E-01 | -2.9692E+00 | 1.9618E+01 | -8.0704E+01 | 2.0446E+02 | -3.1027E+02 |
| 4 | -2.8104 | -2.1584E-01 | 1.5707E-01 | -1.8399E-01 | -2.527E-02 | 7.6396E-01 | -7.314E-01 | -1.2097E+00 |
| 5 | -0.61498 | -2.2646E-01 | 3.1495E-01 | -1.2023E+00 | 4.3024E+00 | -1.1277E+01 | 1.9441E+01 | -2.0706E+01 |
| 6 | 8.5427 | -1.2621E-01 | 1.9311E-01 | -8.4302E-01 | 2.7281E+00 | -6.7227E+00 | 1.1033E+01 | -1.1559E+01 |
| 7 | 1.1779 | -2.3318E-01 | 4.0263E-01 | -7.4799E-01 | 9.6518E-01 | -9.1371E-01 | 4.8851E-01 | -1.2806E-01 |
| 8 | -0.010959 | -4.3851E-01 | 2.2147E+00 | -5.424E+00 | 9.4173E+00 | -1.1696E+01 | 9.725E+00 | -4.894E+00 |
| 9 | -0.36387 | -4.7488E-01 | 1.7231E+00 | -4.045E+00 | 6.8584E+00 | -8.1944E+00 | 6.5357E+00 | -3.2549E+00 |
| 10 | 0.32166 | 1.828E-01 | -4.5364E-01 | 4.6284E-01 | -2.3499E-01 | -1.3822E-02 | 7.0186E-02 | -3.1187E-02 |
| 11 | 11.34 | 5.0417E-01 | -1.1526E+00 | 1.511E+00 | -1.2405E+00 | 6.5014E-01 | -2.1861E-01 | 4.5682E-02 |
| 12 | -3.9401 | -3.3357E-01 | -3.624E-02 | 2.4244E-01 | -1.6662E-01 | 5.4987E-02 | -9.7207E-03 | 8.5428E-04 |
| 13 | -3.189 | -2.7306E-01 | 2.0204E-01 | -1.0019E-01 | 3.1328E-02 | -5.0803E-03 | 1.7016E-05 | 1.4052E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.3311E+02 | -1.3386E+02 |
| 3 | 2.5788E+02 | -8.9906E+01 |
| 4 | 2.5616E+00 | -1.2219E+00 |
| 5 | 1.2346E+01 | -3.1203E+00 |
| 6 | 7.0141E+00 | -1.8284E+00 |
| 7 | 4.0765E-02 | -1.5585E-02 |
| 8 | 1.279E+00 | -1.1565E-01 |
| 9 | 9.0878E-01 | -1.081E-01 |
| 10 | 5.7661E-03 | -4.3264E-04 |
| 11 | -5.3974E-03 | 2.7564E-04 |
| 12 | -2.364E-05 | -6.6976E-07 |
| 13 | -2.1682E-05 | 1.0859E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.265 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.227 | mm | 0.0338 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.912 | mm | 0.0393 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.941 | mm | 0.0635 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.677 | mm | 0.0374 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.829 | mm | 0.0466 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
