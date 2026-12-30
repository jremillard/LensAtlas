# Miniature camera lens, 6 elements, 4.61 mm, f/1.57

- lens: US11550131B2/example-3
- source: US11550131B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.61
- f_number: 1.57
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length;
the table gives 4.679 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1166.55 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3675 | air | 0 in the patent, stop |
| 2 | 2.1543 | 0.4778 | 1.54 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 3.1467 | 0.197 | air | 2 in the patent, asphere |
| 4 | 3.8436 | 0.6498 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -9.9299 | 0.033 | air | 4 in the patent, asphere |
| 6 | 9.8047 | 0.253 | 1.67 / 19.4 | 5 in the patent, element 3, asphere |
| 7 | 3.2176 | 0.4053 | air | 6 in the patent, asphere |
| 8 | 45.793 | 0.4334 | 1.58 / 28.4 | 7 in the patent, element 4, asphere |
| 9 | -10.3081 | 0.3516 | air | 8 in the patent, asphere |
| 10 | -177.996 | 0.917 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -24.0436 | 0.1242 | air | 10 in the patent, asphere |
| 12 | 2.4688 | 0.7778 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.5489 | 0.5206 | air | 12 in the patent, asphere |
| 14 | infinity | 0.1283 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6161 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -9.9987 | 0.1067 | -0.10027 | 0.075286 | -0.04541 | 0.014623 | -0.00182 |  |  |  |
| 3 | -5.8312 | -0.00869 | -0.01946 | -0.00891 | 0.011026 | -0.00203 |  |  |  |  |
| 4 | -7.4169 | -0.00281 | -0.01123 | -0.01729 | 0.022708 | -0.00595 |  |  |  |  |
| 5 | 2.2405 | 0.007402 | -0.04053 | 0.038945 | -0.02747 | 0.010862 | -0.0018 |  |  |  |
| 6 | -26.2678 | -0.03838 | 0.003581 | 0.034745 | -0.05332 | 0.02836 | -0.00485 |  |  |  |
| 7 | -7.8806 | -0.0314 | 0.047962 | -0.03221 | 0.013752 | -0.00597 | 0.002002 |  |  |  |
| 8 | 8 | -0.0172 | -0.04425 | 0.056546 | -0.0303 | 0.0088 | -0.0017 | 0.000196 |  |  |
| 9 | -40.5127 | 0.018217 | -0.13456 | 0.1302 | -0.0727 | 0.027363 | -0.00621 | 0.000635 |  |  |
| 10 | 0 | 0.14697 | -0.24683 | 0.14191 | -0.0471 | 0.008682 | -0.00082038 | 2.92e-05 | 6.1342e-07 | -4.9918e-08 |
| 11 | 0 | 0.17443 | -0.13815 | 0.053624 | -0.01207 | 0.001574 | -0.00012074 | 5.39e-06 | -1.2952e-07 | 1.2976e-09 |
| 12 | -2.3989 | -0.09682 | 0.013381 | 0.020203 | -0.02026 | 0.00904 | -0.0022151 | 0.000301 | -2.0965e-05 | 5.7625e-07 |
| 13 | -5.0861 | -0.05227 | 0.013705 | -0.00143 | -0.00082 | 0.00037 | -6.6744e-05 | 6.17e-06 | -2.849e-07 | 5.1849e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.079 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Real rays leave a blur of 0.02 to 0.2 mm that grows with the field. No single wrong number
  explains it.
- Focal length: the table gives 4.679 mm and the patent prints 4.61. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
