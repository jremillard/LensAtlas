# Miniature camera lens, 7 elements, 5.06 mm, f/1.55

- lens: US10365460B2/embodiment-2
- source: US10365460B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 1.55
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.06 mm at f/1.55, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.608 | air | stop |
| 2 | 2.571 | 0.736 | 1.544 / 56 | element 1, asphere |
| 3 | 12.642 | 0.057 | air | asphere |
| 4 | -74.009 | 0.567 | 1.544 / 56 | element 2, asphere |
| 5 | -20.884 | 0.08 | air | asphere |
| 6 | 2.385 | 0.26 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.634 | 0.49 | air | asphere |
| 8 | 11.626 | 1.228 | 1.544 / 56 | element 4, asphere |
| 9 | -2.073 | 0.09 | air | asphere |
| 10 | -1.424 | 0.589 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.688 | 0.05 | air | asphere |
| 12 | -17.881 | 0.429 | 1.614 / 26 | element 6, asphere |
| 13 | -27.778 | 0.86 | air | asphere |
| 14 | -7.966 | 0.5 | 1.534 / 55.9 | element 7, asphere |
| 15 | 3.099 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5523 | 1.0599E-02 | 1.7788E-03 | -1.2771E-03 | 9.6918E-04 | -4.3131E-04 | 1.8078E-04 | -2.9294E-05 |
| 3 | -20.954 | -2.5037E-02 | 2.0292E-02 | -8.721E-03 | 4.5243E-03 | 1.9186E-03 | -1.4042E-03 | 1.89E-04 |
| 4 | -3.3619 | -3.1524E-03 | 2.1643E-02 | -1.6771E-02 | 1.1051E-02 | -5.299E-04 | -1.1647E-03 | 2.2408E-04 |
| 5 | -1 | 4.6926E-02 | -1.5196E-02 | 5.0327E-03 | -6.6234E-03 | 5.4235E-03 | -2.1161E-03 | 3.2064E-04 |
| 6 | -1.5093 | -9.4761E-02 | 4.5017E-02 | -4.0374E-02 | 2.202E-02 | -7.6499E-03 | 1.5482E-03 | -1.4159E-04 |
| 7 | -3.248 | -5.634E-02 | 3.987E-02 | -2.7116E-02 | 1.1332E-02 | -2.8391E-03 | 5.055E-04 | -5.4542E-05 |
| 8 | -1 | -7.4477E-03 | 7.0249E-03 | -1.2646E-02 | 1.3779E-02 | -8.5453E-03 | 2.5686E-03 | -2.8558E-04 |
| 9 | -3.118 | 6.7859E-03 | -3.1564E-02 | 1.8215E-02 | -2.233E-03 | -1.5897E-03 | 6.2095E-04 | -6.0668E-05 |
| 10 | -1.1951 | 1.3165E-01 | -9.2973E-02 | 5.502E-02 | -2.2317E-02 | 5.9484E-03 | -8.8843E-04 | 5.4402E-05 |
| 11 | -5.1499 | 2.523E-02 | -2.1217E-03 | -8.504E-03 | 4.1235E-03 | -9.1531E-04 | 1.1323E-04 | -6.3605E-06 |
| 12 | 4.5626 | -4.5464E-02 | 4.711E-02 | -3.7405E-02 | 1.484E-02 | -3.4001E-03 | 4.3644E-04 | -2.3716E-05 |
| 13 | 6.4513 | -1.0274E-01 | 7.2963E-02 | -3.6222E-02 | 1.0607E-02 | -1.6772E-03 | 1.3437E-04 | -4.3091E-06 |
| 14 | -6.693 | -8.0545E-02 | 1.9314E-02 | -2.6261E-03 | 3.9119E-04 | -4.8759E-05 | 3.2908E-06 | -8.6817E-08 |
| 15 | -14.876 | -2.1049E-02 | 2.1789E-03 | 1.4977E-04 | -9.3967E-05 | 1.3266E-05 | -8.5447E-07 | 2.1338E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.78 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 53.28 | mm | 0.426 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.39 | mm | 0.0751 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -108.68 | mm | 0.869 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -83.15 | mm | 0.665 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -106.903): element 5 is a weak meniscus (R
  -1.424/-1.688) whose f is very sensitive; rounded radii give -106.9 against -108.68.
