# Miniature camera lens, 7 elements, 6.67 mm, f/1.88

- lens: US12158562B2/example-6
- source: US12158562B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.67
- f_number: 1.88
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 7
elements and 14 aspheric surfaces. The focal length is 6.67 mm at f/1.88, with a half field of 42.2
degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8642 | 0.622 | 1.535 / 55.69 | element 1, asphere |
| 2 | 4.9569 | 0.1575 | air | asphere |
| 3 | infinity | 0.0152 | air | stop |
| 4 | 5.0407 | 0.63 | 1.535 / 55.69 | element 2, asphere |
| 5 | -50.4417 | 0.03 | air | asphere |
| 6 | 17.4977 | 0.3 | 1.661 / 20.37 | element 3, asphere |
| 7 | 5.3296 | 0.5399 | air | asphere |
| 8 | -122.207 | 0.4193 | 1.535 / 55.69 | element 4, asphere |
| 9 | -16.3541 | 0.5351 | air | asphere |
| 10 | -9.0682 | 0.4049 | 1.661 / 20.37 | element 5, asphere |
| 11 | 20.4917 | 0.1892 | air | asphere |
| 12 | 3.0681 | 1.0549 | 1.614 / 25.59 | element 6, asphere |
| 13 | 8.6239 | 0.7171 | air | asphere |
| 14 | 4.7963 | 0.8275 | 1.535 / 55.69 | element 7, asphere |
| 15 | 2.2757 | 0.5 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.8586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.239301 | 5.001384E-03 | -5.735291E-03 | 6.076302E-03 | -8.085853E-03 | 5.867824E-03 | -2.69969E-03 | 7.590323E-04 |
| 2 | -44.13349 | 2.619054E-02 | -4.685425E-02 | 4.012432E-02 | -3.277799E-02 | 2.089369E-02 | -8.792721E-03 | 2.273962E-03 |
| 4 | -82.85783 | 6.658274E-02 | -9.86226E-02 | 1.043293E-01 | -8.518533E-02 | 5.119217E-02 | -2.033668E-02 | 4.97343E-03 |
| 5 | 0 | 1.619229E-02 | -4.19839E-02 | 4.945194E-02 | -4.658936E-02 | 3.552481E-02 | -1.897892E-02 | 6.269114E-03 |
| 6 | 0 | 1.025591E-02 | -3.78647E-02 | 5.356294E-02 | -5.440669E-02 | 4.181126E-02 | -2.240571E-02 | 7.589686E-03 |
| 7 | -2.139953 | -7.220425E-04 | 5.403466E-04 | 7.652225E-04 | 1.724689E-03 | -2.051399E-03 | 9.780406E-04 | -1.590413E-04 |
| 8 | 0 | -1.622422E-02 | -6.810502E-03 | 1.105591E-02 | -2.072664E-02 | 2.167889E-02 | -1.327505E-02 | 4.813962E-03 |
| 9 | 0 | -1.374153E-02 | 4.908028E-04 | -3.536142E-03 | -7.387937E-04 | 2.849025E-03 | -1.926448E-03 | 6.813713E-04 |
| 10 | 7.306567 | -1.707288E-02 | 1.863097E-02 | -1.06458E-02 | 3.006603E-03 | -7.749457E-04 | 2.927627E-04 | -7.605686E-05 |
| 11 | 0 | -8.615693E-02 | 5.291339E-02 | -2.63287E-02 | 9.609119E-03 | -2.673211E-03 | 5.529481E-04 | -7.525085E-05 |
| 12 | -3.965167 | -5.066554E-02 | 2.532976E-02 | -1.299126E-02 | 4.514278E-03 | -1.109119E-03 | 1.894617E-04 | -2.124096E-05 |
| 13 | 3.711253 | 5.441687E-03 | -4.500987E-03 | 4.129237E-04 | 5.470898E-05 | -2.069988E-05 | 2.771694E-06 | -2.019998E-07 |
| 14 | -5.129381 | -7.037105E-02 | 2.059645E-02 | -4.863987E-03 | 7.742147E-04 | -7.770568E-05 | 4.890061E-06 | -1.880855E-07 |
| 15 | -5.972971 | -3.285238E-02 | 7.730932E-03 | -1.384907E-03 | 1.560089E-04 | -1.121279E-05 | 5.261582E-07 | -1.581154E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.16097E-04 | 7.339351E-06 |
| 2 | -3.276961E-04 | 2.01019E-05 |
| 4 | -6.761359E-04 | 3.878471E-05 |
| 5 | -1.130888E-03 | 8.468839E-05 |
| 6 | -1.429466E-03 | 1.132318E-04 |
| 7 | -6.785843E-06 | 3.235464E-06 |
| 8 | -9.368723E-04 | 7.445499E-05 |
| 9 | -1.216418E-04 | 8.354994E-06 |
| 10 | 9.659436E-06 | -4.728054E-07 |
| 11 | 5.742285E-06 | -1.82909E-07 |
| 12 | 1.386362E-06 | -3.924191E-08 |
| 13 | 7.929836E-09 | -1.312193E-10 |
| 14 | 4.053273E-09 | -3.757735E-11 |
| 15 | 2.774942E-10 | -2.158794E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.67 | mm | 0.0267 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.2 deg | 6.13 | mm | 0.123 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
