# Miniature camera lens, 8 elements, 4.44 mm, f/1.5

- lens: US10571661B2/embodiment-7
- source: US10571661B2
- example: Embodiment 7, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 1.5
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 4.44 mm at f/1.5, with a half field of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 2.363 | 0.684 | 1.544 / 56 | element 1, asphere |
| 3 | 5 | 0.03 | air | asphere |
| 4 | 3.131 | 0.241 | 1.669 / 19.4 | element 2, asphere |
| 5 | 2.318 | 0.241 | air | asphere |
| 6 | 2.723 | 0.518 | 1.544 / 56 | element 3, asphere |
| 7 | 7.341 | 0.043 | air | asphere |
| 8 | infinity | 0.413 | air |  |
| 9 | 1069.663 | 0.356 | 1.666 / 19.7 | element 4, asphere |
| 10 | 11.807 | 0.141 | air | asphere |
| 11 | -5.232 | 0.528 | 1.539 / 55.9 | element 5, asphere |
| 12 | -1.908 | 0.075 | air | asphere |
| 13 | 6.376 | 0.414 | 1.651 / 21.1 | element 6, asphere |
| 14 | 3.777 | 0.37 | air | asphere |
| 15 | 1.412 | 0.379 | 1.513 / 55.5 | element 7, asphere |
| 16 | 1.016 | 0.285 | air | asphere |
| 17 | 2.683 | 0.311 | 1.513 / 55.5 | element 8, asphere |
| 18 | 2.326 | 0.299 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.09091 | 5.8347E-05 | 1.343E-03 | -8.4355E-03 | 6.1335E-03 | -2.9734E-03 | 4.28E-04 | 0 |
| 3 | -0.65336 | -2.8838E-02 | -2.8326E-02 | 2.2668E-02 | -7.2569E-03 | 6.4819E-04 | 0 | 0 |
| 4 | -26.269 | 6.1769E-03 | -7.7454E-02 | 8.7631E-02 | -4.3446E-02 | 1.2359E-02 | -1.6036E-03 | 0 |
| 5 | -12.506 | 6.2863E-03 | -3.9205E-02 | 4.3006E-02 | -1.2675E-02 | -8.3353E-04 | 1.115E-03 | 0 |
| 6 | -11.243 | 2.3863E-02 | -5.1754E-02 | 3.2473E-02 | -1.882E-02 | 6.5114E-03 | -7.1158E-04 | 0 |
| 7 | 3.4703 | -2.0332E-02 | -9.0551E-03 | -1.8762E-02 | 1.5119E-02 | -4.6293E-03 | 3.3959E-04 | 0 |
| 9 | -21.585 | -1.0355E-01 | 6.0574E-02 | -1.2101E-01 | 7.7241E-02 | 2.6013E-03 | -1.7012E-02 | 4.1129E-03 |
| 10 | 53.878 | -2.0154E-01 | 3.8668E-01 | -5.8192E-01 | 4.5911E-01 | -1.9318E-01 | 4.0767E-02 | -3.3459E-03 |
| 11 | 9.1327 | -2.0223E-01 | 6.3873E-01 | -8.998E-01 | 7.1865E-01 | -3.3543E-01 | 8.9232E-02 | -1.2401E-02 |
| 12 | -1.2472 | 3.7248E-02 | -3.9594E-02 | 1.7445E-02 | 1.2601E-02 | -1.4168E-02 | 4.6087E-03 | -5.0457E-04 |
| 13 | 2.8762 | 1.3797E-01 | -2.5431E-01 | 2.1006E-01 | -1.1952E-01 | 4.5358E-02 | -1.1179E-02 | 1.6142E-03 |
| 14 | -6.7174 | 4.5467E-02 | -8.1099E-02 | 4.2496E-02 | -1.4165E-02 | 2.8942E-03 | -3.1523E-04 | 1.3866E-05 |
| 15 | -6.2724 | -1.4691E-01 | 2.4563E-02 | -3.165E-03 | 4.4234E-03 | -2.176E-03 | 4.9708E-04 | -6.0641E-05 |
| 16 | -4.0121 | -1.3891E-01 | 6.7302E-02 | -2.29E-02 | 4.8428E-03 | -5.0171E-04 | 3.2094E-07 | 5.016E-06 |
| 17 | -90 | -1.069E-01 | 1.2531E-01 | -6.4542E-02 | 1.8001E-02 | -2.9823E-03 | 3.0288E-04 | -1.8551E-05 |
| 18 | -65.886 | -6.0163E-02 | 6.1593E-02 | -2.7041E-02 | 6.3193E-03 | -8.7498E-04 | 7.4617E-05 | -3.8722E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -7.0049E-06 | 0 |
| 11 | 6.9306E-04 | 0 |
| 12 | 0 | 0 |
| 13 | -1.0127E-04 | 0 |
| 14 | 0 | 0 |
| 15 | 3.8323E-06 | -9.844E-08 |
| 16 | -4.3105E-07 | 1.1697E-08 |
| 17 | 6.3046E-07 | -9.151E-09 |
| 18 | 1.129E-07 | -1.4278E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.55 | mm | 0.0604 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.14 | mm | 0.121 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.65 | mm | 0.0612 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.93 | mm | 0.143 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.27 | mm | 0.0422 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.2 | mm | 0.122 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -10.44 | mm | 0.0835 | printed | TABLE-US-00030 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -48.31 | mm | 0.386 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
