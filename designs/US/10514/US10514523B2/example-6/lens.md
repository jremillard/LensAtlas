# Miniature camera lens, 6 elements, 0.861 mm, f/2.4

- lens: US10514523B2/example-6
- source: US10514523B2
- example: Example 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.861
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system and electronic device". It has 6 elements and 8 aspheric surfaces. The focal
length is 0.861 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.363613438 | 0.331 | 1.545 / 55.961 | element 1, asphere |
| 2 | 0.711941781 | 0.501 | air | asphere |
| 3 | -8.263307468 | 1.1 | 1.642 / 22.455 | element 2, asphere |
| 4 | -2.769365156 | 0.05 | air | asphere |
| 5 | infinity | 0.207 | air |  |
| 6 | 0.854500552 | 0.584 | 1.545 / 55.961 | element 3, asphere |
| 7 | -0.558945876 | 0.05 | air | asphere |
| 8 | -0.553573254 | 0.236 | 1.642 / 22.455 | element 4, asphere |
| 9 | -2.545571391 | 0.456 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 | element 5 |
| 11 | infinity | 0.396 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.13 | element 6 |
| 13 | infinity | 0.178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -26.07698 | 2.378338E-01 | -3.389929E-01 | 3.094579E-01 | -1.717778E-01 | 5.706804E-02 | -1.042602E-02 | 8.06833E-04 |
| 2 | -1.816637 | 6.395066E-01 | 1.464898E+00 | -1.646253E+01 | 1.00691E+02 | -3.73676E+02 | 7.251352E+02 | -5.479885E+02 |
| 3 | 170.8498 | -4.883793E-01 | -9.328574E-02 | -9.781808E-01 | 4.011857E+00 | 3.197411E-19 | -2.490499E-22 | 2.531377E-25 |
| 4 | 15.57436 | -6.320153E-01 | 2.513579E+00 | -6.521371E+00 | 1.620456E+01 | -4.961959E-19 | 2.854774E-22 | -5.508137E-26 |
| 6 | -1.808118 | -5.524492E-01 | 3.204509E+00 | -3.048307E+01 | 2.4489E+02 | -1.243961E+03 | 3.340361E+03 | -3.616847E+03 |
| 7 | -2.505006 | 7.400462E-01 | -5.964003E+00 | 9.697633E+00 | 1.036501E+02 | -8.523414E+02 | 2.619806E+03 | -2.965546E+03 |
| 8 | -1.616549 | 2.751917E+00 | -1.412066E+01 | 2.554096E+01 | 1.925732E+02 | -1.740792E+03 | 5.643507E+03 | -6.700631E+03 |
| 9 | 4.226397 | 1.512948E+00 | -3.677822E+00 | 1.370159E+00 | 4.821261E+01 | -2.710777E+02 | 6.643953E+02 | -6.249709E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.861 | mm | 0.651 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The focal length is not printed for this example. The ratio of the third thickness to it (TP3/f =
  0.67775) gives 0.8617 mm and the ratio to the first element (0.76213) gives 0.8611 mm. The patent
  prints 2.41135 mm for FST and 2.22 for FST/HEP; half of HEP is printed as 0.179 mm, which gives
  F/2.4, so 2.41135 seems to be the F-number.
- The patent prints a half field of 36 degrees, but the chief ray at 36 degrees reaches only 0.56 mm
  of the image height of 1.25 mm. The image height is used here.
