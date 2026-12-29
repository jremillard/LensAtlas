# Miniature camera lens, 8 elements, 3.87 mm, f/1.65

- lens: US11988812B2/example-1
- source: US11988812B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
group". It has 8 elements and 16 aspheric surfaces. The focal length is 3.87 mm at f/1.65.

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
- Field: image heights up to 3.56.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2228 | air | stop in the patent, stop |
| 2 | 2.5672 | 0.3886 | 1.59 / 68.3 | 1 in the patent, element 1, asphere |
| 3 | 4.6537 | 0.2069 | air | 2 in the patent, asphere |
| 4 | 14.0343 | 0.3559 | 1.49 / 70.3 | 3 in the patent, element 2, asphere |
| 5 | -6.5596 | 0.1 | air | 4 in the patent, asphere |
| 6 | 3.7924 | 0.2 | 1.76 / 27.6 | 5 in the patent, element 3, asphere |
| 7 | 2.2056 | 0.3244 | air | 6 in the patent, asphere |
| 8 | -6.6682 | 0.6815 | 1.62 / 60.3 | 7 in the patent, element 4, asphere |
| 9 | -1.7869 | 0.1 | air | 8 in the patent, asphere |
| 10 | -5.4015 | 0.4047 | 1.69 / 50.5 | 9 in the patent, element 5, asphere |
| 11 | -6.2993 | 0.1 | air | 10 in the patent, asphere |
| 12 | 2.2934 | 0.2 | 1.7 / 30.3 | 11 in the patent, element 6, asphere |
| 13 | 2.0014 | 0.8813 | air | 12 in the patent, asphere |
| 14 | 4.0554 | 0.3037 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 8.7342 | 0.6008 | air | 14 in the patent, asphere |
| 16 | -4.25 | 0.2 | 1.65 / 44.7 | 15 in the patent, element 8, asphere |
| 17 | 3.6956 | 0.2024 | air | 16 in the patent, asphere |
| 18 | infinity | 0.2 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.0811 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.512 | -1.028E-02 | 2.7364E-02 | -1.4701E-01 | 4.3095E-01 | -7.5024E-01 | 8.0456E-01 | -5.218E-01 |
| 3 | 4.1873 | -2.371E-02 | -9.374E-02 | 4.1107E-01 | -1.1358E+00 | 2.0098E+00 | -2.2577E+00 | 1.5581E+00 |
| 4 | 80 | -5.695E-02 | -6.485E-02 | 1.065E-01 | -2.2168E-01 | 4.826E-01 | -6.9405E-01 | 5.8947E-01 |
| 5 | -28.7651 | -5.436E-02 | -1.2379E-01 | 2.9279E-01 | -2.998E-01 | 4.6144E-02 | 2.2996E-01 | -2.5776E-01 |
| 6 | 2.4813 | -1.6956E-01 | -1.0788E-01 | 2.4918E-01 | -5.199E-02 | -5.2328E-01 | 9.0138E-01 | -6.9936E-01 |
| 7 | -0.1677 | -1.4037E-01 | -7.611E-02 | 2.8774E-01 | -4.1699E-01 | 3.5529E-01 | -1.9303E-01 | 6.836E-02 |
| 8 | -1.1205 | 7.361E-03 | -3E-04 | -3.025E-02 | 8.1011E-02 | -9.145E-02 | 3.8366E-02 | 2.982E-03 |
| 9 | 0.0039 | -2.95E-03 | 7.008E-02 | -1.1262E-01 | 1.1892E-01 | -7.305E-02 | 2.1871E-02 | -6E-04 |
| 10 | -1.1101 | -4.83E-02 | 8.1461E-02 | -1.1878E-01 | 1.2531E-01 | -9.108E-02 | 4.3698E-02 | -1.314E-02 |
| 11 | -5.6816 | -7.492E-02 | 3.9225E-02 | -4.952E-02 | 4.9562E-02 | -3.357E-02 | 1.5254E-02 | -4.57E-03 |
| 12 | 0.3333 | -1.2218E-01 | 4.525E-02 | -6.694E-02 | 5.8834E-02 | -3.082E-02 | 1.0115E-02 | -2.22E-03 |
| 13 | -0.0413 | -1.2002E-01 | 4.8185E-02 | -6.339E-02 | 5.613E-02 | -3.024E-02 | 9.981E-03 | -2.02E-03 |
| 14 | -7.28 | -1.694E-02 | -2.375E-02 | 2.6262E-02 | -3.251E-02 | 2.3502E-02 | -1.064E-02 | 2.993E-03 |
| 15 | 7.3945 | 1.3438E-02 | -2.155E-02 | 1.0266E-02 | -3.27E-03 | 7.62E-04 | -1.4E-04 | 1.72E-05 |
| 16 | -0.1107 | -8.186E-02 | 5.2793E-02 | -1.015E-02 | 1.07E-04 | 2.63E-04 | -4.6E-05 | 3.7E-06 |
| 17 | -21.6593 | -5.024E-02 | 2.4566E-02 | -6.45E-03 | 8.23E-04 | -2.6E-05 | -7.1E-06 | 1.06E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.8752E-01 | -2.879E-02 |
| 3 | -6.0392E-01 | 1.0062E-01 |
| 4 | -2.7196E-01 | 5.2854E-02 |
| 5 | 1.1707E-01 | -2.015E-02 |
| 6 | 2.7324E-01 | -4.376E-02 |
| 7 | -1.476E-02 | 1.475E-03 |
| 8 | -6.32E-03 | 1.222E-03 |
| 9 | -1.16E-03 | 1.75E-04 |
| 10 | 2.249E-03 | -1.7E-04 |
| 11 | 8.29E-04 | -6.9E-05 |
| 12 | 3.3E-04 | -2.6E-05 |
| 13 | 2.33E-04 | -1.2E-05 |
| 14 | -4.8E-04 | 3.43E-05 |
| 15 | -1.3E-06 | 3.94E-08 |
| 16 | -1.5E-07 | 2.38E-09 |
| 17 | -6E-08 | 1.25E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 13.56 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.25 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.73 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -67.59 | mm | 0.541 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -31.16 | mm | 0.249 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `f_element2` (calculated 9.17506): 9.25 vs 9.175; index printed rounded to
  1.49.
- Field: the text prints this height.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 36.2 degrees are totally reflected at surface 15, and the largest
  image height reached is 2.46 mm. No single misprint was found that explains it, so the table
  stays as printed.
