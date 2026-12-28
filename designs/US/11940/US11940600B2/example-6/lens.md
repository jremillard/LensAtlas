# Wide-angle lens, 7 elements, 2 mm

- lens: US11940600B2/example-6
- source: US11940600B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: not given
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
7 elements and 14 aspheric surfaces. The focal length is 2 mm, with a half field of 62.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.0932 | 0.3462 | 1.54 / 55.9 | element 1, asphere |
| 2 | 10.7872 | 0.2631 | air | asphere |
| 3 | 1.7157 | 0.3611 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.5236 | 0.2064 | air | asphere |
| 5 | infinity | 0.024 | air | stop in the patent, stop |
| 6 | 2.8043 | 0.6976 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2.1535 | 0.0839 | air | 6 in the patent, asphere |
| 8 | -9.4889 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 3.4066 | 0.024 | air | 8 in the patent, asphere |
| 10 | 7.7682 | 0.2784 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 1408.407 | 0.024 | air | 10 in the patent, asphere |
| 12 | 24.3827 | 0.6167 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.4222 | 0.1963 | air | 12 in the patent, asphere |
| 14 | 1.0325 | 0.4339 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6614 | 0.5289 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5195 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -27.5657 | 3.1024E-01 | -3.6216E-01 | 3.2253E-01 | -2.0676E-01 | 8.6709E-02 | -2.1148E-02 | 2.2493E-03 |
| 2 | -6.8069 | 8.8762E-01 | -1.2956E+00 | 1.9462E+00 | -2.3711E+00 | 1.6803E+00 | -8.0765E-01 | 2.5747E-01 |
| 3 | 1.7303 | 1.9081E-01 | -5.2936E-01 | 1.2018E+00 | -2.5406E+00 | 3.1119E+00 | -3.0957E+00 | 2.0272E+00 |
| 4 | 5.3277 | 2.1034E-01 | -4.8553E-01 | 4.453E+00 | -2.2348E+01 | 6.6781E+01 | -1.0852E+02 | 8.2619E+01 |
| 6 | 2.9617 | 7.2992E-02 | -6.4547E-01 | 9.8682E+00 | -9.806E+01 | 5.7269E+02 | -2.0267E+03 | 4.1776E+03 |
| 7 | 4.253 | -3.9771E-01 | -8.2368E-02 | 5.549E+00 | -4.7083E+01 | 2.0364E+02 | -5.2488E+02 | 8.1922E+02 |
| 8 | 39.2989 | -8.6496E-01 | 1.6898E+00 | -5.9299E+00 | 1.7681E+01 | -4.4459E+01 | 8.044E+01 | -7.3818E+01 |
| 9 | -53.1769 | -7.0335E-01 | 3.1055E+00 | -1.244E+01 | 3.3226E+01 | -5.5412E+01 | 5.4715E+01 | -2.681E+01 |
| 10 | -99 | -3.5306E-01 | 3.0566E+00 | -1.5171E+01 | 4.5234E+01 | -8.4914E+01 | 1.0131E+02 | -7.4419E+01 |
| 11 | -99 | -1.6431E-02 | 9.7025E-01 | -5.9717E+00 | 1.8349E+01 | -3.3239E+01 | 3.6917E+01 | -2.4808E+01 |
| 12 | 46.3515 | -4.5787E-02 | 5.4324E-01 | -3.674E+00 | 1.2504E+01 | -2.3761E+01 | 2.6799E+01 | -1.7912E+01 |
| 13 | -0.2149 | -3.7462E-01 | 1.8133E+00 | -4.8661E+00 | 9.0777E+00 | -1.1041E+01 | 8.6308E+00 | -4.1454E+00 |
| 14 | -7.6486 | -4.0112E-01 | 5.1166E-01 | -7.4008E-01 | 8.5001E-01 | -6.9935E-01 | 3.6607E-01 | -1.1173E-01 |
| 15 | -3.2466 | -2.3136E-01 | 2.3154E-01 | -1.7612E-01 | 9.4294E-02 | -3.4965E-02 | 8.7411E-03 | -1.3985E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -4.5383E+03 | 1.9383E+03 |
| 7 | -7.1607E+02 | 2.6719E+02 |
| 8 | 1.4877E+01 | 1.2576E+01 |
| 9 | 2.3529E+00 | 1.9082E+00 |
| 10 | 3.0699E+01 | -5.4564E+00 |
| 11 | 9.3152E+00 | -1.5115E+00 |
| 12 | 6.5816E+00 | -1.0301E+00 |
| 13 | 1.1016E+00 | -1.2294E-01 |
| 14 | 1.8197E-02 | -1.2652E-03 |
| 15 | 1.2868E-04 | -5.1619E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.08 | mm | 0.0566 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.31 | mm | 0.114 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00016 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.5 deg | 3.03 | mm | 0.0606 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element3` (calculated 2.3311): 2.35 vs 2.331; index printed to two decimals.
