# Miniature camera lens, 6 elements, 4.16 mm, f/2.3

- lens: US10310229B2/embodiment-5
- source: US10310229B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.3
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.16 mm at f/2.3, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.832 | 0.248 | 1.534 / 55.9 | element 1, asphere |
| 2 | 1.73 | 0.302 | air | asphere |
| 3 | infinity | -0.22 | air | stop |
| 4 | 1.451 | 0.483 | 1.544 / 55.9 | element 2, asphere |
| 5 | 20.341 | 0.065 | air | asphere |
| 6 | 5.954 | 0.277 | 1.671 / 19.3 | element 3, asphere |
| 7 | 2.588 | 0.405 | air | asphere |
| 8 | -52.833 | 0.43 | 1.671 / 19.3 | element 4, asphere |
| 9 | -20.155 | 0.49 | air | asphere |
| 10 | -26.077 | 0.284 | 1.639 / 23.3 | element 5, asphere |
| 11 | 220.016 | 0.229 | air | asphere |
| 12 | 2.027 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.403 | 0.28 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3236 | -5.1602E-02 | -3.3182E-03 | -4.1625E-02 | 4.8369E-02 | -1.5158E-02 | 6.5256E-04 | 0 |
| 2 | -4.1135 | -8.0019E-02 | -4.6764E-02 | 6.6002E-02 | 1.5062E-02 | -3.3436E-02 | 9.7645E-03 | 0 |
| 4 | -1.2118 | -2.8883E-02 | 3.3726E-03 | 4.2291E-02 | 8.3803E-04 | -1.0238E-02 | -1.065E-02 | 0 |
| 5 | 20 | -7.2354E-02 | 1.4529E-01 | -2.2747E-01 | 1.9205E-01 | -6.0767E-02 | -1.8546E-02 | 0 |
| 6 | 0.83917 | -1.1216E-01 | 2.2875E-01 | -1.9262E-01 | 7.7032E-02 | 3.9404E-02 | -4.0853E-02 | 0 |
| 7 | -12.916 | 5.6662E-02 | 6.0453E-02 | 8.1492E-02 | -1.7945E-01 | 1.6967E-01 | -2.5149E-02 | 0 |
| 8 | -77.796 | -6.9964E-02 | -8.2241E-02 | 3.6452E-01 | -8.1995E-01 | 1.0314E+00 | -6.701E-01 | 1.7293E-01 |
| 9 | 20 | -5.0941E-02 | -8.5891E-02 | 1.7567E-01 | -1.9063E-01 | 1.1406E-01 | -2.6368E-02 | 0 |
| 10 | -50 | 5.4502E-02 | -2.6759E-01 | 5.2756E-01 | -9.5235E-01 | 9.37E-01 | -4.7511E-01 | 9.4873E-02 |
| 11 | -1 | -1.4464E-01 | 3.4386E-01 | -5.3729E-01 | 4.3324E-01 | -1.9846E-01 | 4.822E-02 | -4.7596E-03 |
| 12 | -22.347 | -1.9617E-01 | 1.1783E-01 | -3.768E-02 | 6.8453E-03 | -6.8294E-04 | 3.3283E-05 | -5.5807E-07 |
| 13 | -6.8084 | -9.0504E-02 | 3.6692E-02 | -1.057E-02 | 1.8733E-03 | -1.8727E-04 | 7.8053E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -367.97 | mm | 2.94 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.32 | mm | 0.387 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -36.48 | mm | 0.292 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.97 | mm | 0.112 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -378.786): very weak element; its printed focal length
  is very sensitive to the rounding of radii, thickness and index.
