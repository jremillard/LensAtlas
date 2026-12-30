# Miniature camera lens, 9 elements, 6.897 mm

- lens: US12591111B2/example-1
- source: US12591111B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.897
- f_number: 1.82
- half_field_deg: 37.55
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.897 mm, with a half field
of 37.55 degrees.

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
- Half field: 37.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.734 | 0.92 | 1.546 / 56 | element 1, asphere |
| 2 | 12.479 | 0.065 | air | asphere |
| 3 | 12.093 | 0.28 | 1.546 / 56 | element 2, asphere |
| 4 | 14.467 | 0.062 | air | asphere |
| 5 | 9.129 | 0.26 | 1.687 / 18.4 | element 3, asphere |
| 6 | 4.775 | 0.466 | air | asphere |
| 7 | -48 | 0.325 | 1.546 / 56 | element 4, asphere |
| 8 | -53.114 | 0.278 | air | asphere |
| 9 | 50.934 | 0.4 | 1.667 / 20.4 | element 5, asphere |
| 10 | 20.518 | 0.587 | air | asphere |
| 11 | 11.504 | 0.5 | 1.57 / 37.4 | element 6, asphere |
| 12 | 15.852 | 0.517 | air | asphere |
| 13 | 3.582 | 0.452 | 1.546 / 56 | element 7, asphere |
| 14 | 12.821 | 0.092 | air | asphere |
| 15 | 17 | 0.38 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.313 | 0.769 | air | asphere |
| 17 | 6.016 | 0.503 | 1.546 / 56 | element 9, asphere |
| 18 | 2.039 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0326 | 2.441E-03 | 3.1053E-02 | -1.3452E-01 | 3.6208E-01 | -6.3633E-01 | 7.638E-01 | -6.4474E-01 |
| 2 | 24.3421 | -3.5443E-02 | 1.215E-01 | -3.8349E-01 | 8.3596E-01 | -1.249E+00 | 1.3198E+00 | -1.013E+00 |
| 3 | 24.2242 | -4.6677E-02 | 1.7189E-01 | -5.3083E-01 | 1.1551E+00 | -1.7431E+00 | 1.8649E+00 | -1.4457E+00 |
| 4 | 25.2574 | -5.8967E-02 | 2.4763E-01 | -8.145E-01 | 1.9429E+00 | -3.31E+00 | 4.0527E+00 | -3.6075E+00 |
| 5 | 18.9554 | -6.419E-02 | 2.5472E-01 | -9.7568E-01 | 2.723E+00 | -5.354E+00 | 7.4915E+00 | -7.5615E+00 |
| 6 | 2.31 | -1.7476E-02 | -7.8887E-03 | 2.1642E-01 | -1.0915E+00 | 3.2672E+00 | -6.5148E+00 | 9.0536E+00 |
| 7 | 82.7021 | 9.9813E-03 | -2.3849E-01 | 1.2867E+00 | -4.3816E+00 | 9.9948E+00 | -1.5879E+01 | 1.7995E+01 |
| 8 | 42.8501 | -2.8128E-02 | 8.1781E-02 | -4.6043E-01 | 1.6464E+00 | -3.8693E+00 | 6.2268E+00 | -7.0562E+00 |
| 9 | 5.8806 | -5.4685E-02 | 9.4803E-02 | -3.5301E-01 | 9.1326E-01 | -1.6528E+00 | 2.141E+00 | -2.0263E+00 |
| 10 | -4.3158 | -3.9563E-02 | 2.3972E-05 | 6.596E-02 | -2.1373E-01 | 3.8519E-01 | -4.5707E-01 | 3.7703E-01 |
| 11 | -32.0457 | -4.2872E-02 | 1.8417E-02 | 3.2826E-04 | -1.1405E-02 | 1.2238E-02 | -7.7555E-03 | 3.3825E-03 |
| 12 | -83.0221 | -6.2968E-02 | 1.3082E-02 | 1.4738E-02 | -2.4038E-02 | 1.9188E-02 | -1.0015E-02 | 3.6327E-03 |
| 13 | -4.3714 | -1.2461E-03 | -1.3615E-02 | 1.1855E-02 | -7.0739E-03 | 2.6897E-03 | -6.8687E-04 | 1.233E-04 |
| 14 | -31.5006 | 3.3135E-02 | -1.2894E-02 | 2.7413E-03 | -5.1947E-04 | -5.4274E-06 | 5.3302E-05 | -1.9509E-05 |
| 15 | -32.6222 | 2.1339E-02 | 5.5867E-03 | -1.1823E-02 | 6.2895E-03 | -2.0035E-03 | 4.3581E-04 | -6.7772E-05 |
| 16 | 11.9115 | 1.7467E-02 | 6.1406E-03 | -9.3145E-03 | 4.0879E-03 | -1.0568E-03 | 1.8294E-04 | -2.2175E-05 |
| 17 | -69.6098 | -6.7992E-02 | 2.3111E-02 | -4.4671E-03 | 1.6842E-04 | 1.5746E-04 | -4.6128E-05 | 6.8275E-06 |
| 18 | -6.9418 | -4.5792E-02 | 1.5896E-02 | -4.362E-03 | 8.4293E-04 | -1.0754E-04 | 6.6955E-06 | 4.1532E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8905E-01 | -1.686E-01 | 5.2051E-02 | -1.1171E-02 | 1.5839E-03 | -1.3335E-04 | 5.0481E-06 |
| 2 | 5.7331E-01 | -2.4E-01 | 7.3536E-02 | -1.6043E-02 | 2.36E-03 | -2.0972E-04 | 8.4982E-06 |
| 3 | 8.2268E-01 | -3.4433E-01 | 1.0487E-01 | -2.2618E-02 | 3.2738E-03 | -2.852E-04 | 1.1301E-05 |
| 4 | 2.3519E+00 | -1.122E+00 | 3.8707E-01 | -9.3938E-02 | 1.5202E-02 | -1.4718E-03 | 6.4441E-05 |
| 5 | 5.5511E+00 | -2.9633E+00 | 1.1374E+00 | -3.0557E-01 | 5.4506E-02 | -5.7952E-03 | 2.7779E-04 |
| 6 | -8.9532E+00 | 6.3386E+00 | -3.1887E+00 | 1.1126E+00 | -2.5593E-01 | 3.4894E-02 | -2.1355E-03 |
| 7 | -1.4722E+01 | 8.7059E+00 | -3.6822E+00 | 1.0848E+00 | -2.1121E-01 | 2.44E-02 | -1.265E-03 |
| 8 | 5.7201E+00 | -3.3311E+00 | 1.382E+00 | -3.9857E-01 | 7.5918E-02 | -8.5853E-03 | 4.3644E-04 |
| 9 | 1.417E+00 | -7.3261E-01 | 2.7668E-01 | -7.417E-02 | 1.3353E-02 | -1.4451E-03 | 7.0917E-05 |
| 10 | -2.2129E-01 | 9.3045E-02 | -2.7824E-02 | 5.7771E-03 | -7.9163E-04 | 6.4379E-05 | -2.3537E-06 |
| 11 | -1.0576E-03 | 2.3999E-04 | -3.9386E-05 | 4.5706E-06 | -3.5571E-07 | 1.6609E-08 | -3.5018E-10 |
| 12 | -9.3159E-04 | 1.6924E-04 | -2.1578E-05 | 1.885E-06 | -1.0733E-07 | 3.5869E-09 | -5.3347E-11 |
| 13 | -1.5912E-05 | 1.4834E-06 | -9.8929E-08 | 4.5969E-09 | -1.412E-10 | 2.575E-12 | -2.1096E-14 |
| 14 | 3.8231E-06 | -4.7717E-07 | 3.9807E-08 | -2.2223E-09 | 7.9953E-11 | -1.6793E-12 | 1.5661E-14 |
| 15 | 7.6909E-06 | -6.4115E-07 | 3.8996E-08 | -1.6886E-09 | 4.9405E-11 | -8.757E-13 | 7.0957E-15 |
| 16 | 1.9153E-06 | -1.1823E-07 | 5.1708E-09 | -1.5679E-10 | 3.1615E-12 | -3.8863E-14 | 2.2751E-16 |
| 17 | -6.4176E-07 | 4.0798E-08 | -1.7825E-09 | 5.2871E-11 | -1.0188E-12 | 1.1517E-14 | -5.8018E-17 |
| 18 | -1.4313E-07 | 1.6069E-08 | -1.0577E-09 | 4.4095E-11 | -1.1477E-12 | 1.7069E-14 | -1.1095E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.897 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.202 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 129.516 | mm | 1.04 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.934 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -933.596 | mm | 7.47 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -51.789 | mm | 0.414 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 70.584 | mm | 0.565 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.946 | mm | 0.0716 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -886.213 | mm | 7.09 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.912 | mm | 0.0473 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- The printed F-number is 1.82, but the aspheric coefficients, printed to 5 digits up to the 30th
  order, lose all accuracy beyond about 1.6 mm from the axis, so the full aperture and the outermost
  field cannot be traced; a smaller aperture is used.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
