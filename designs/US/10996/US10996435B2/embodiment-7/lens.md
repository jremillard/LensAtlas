# Miniature camera lens, 7 elements, 4.242 mm, f/1.55

- lens: US10996435B2/embodiment-7
- source: US10996435B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.242
- f_number: 1.55
- half_field_deg: 39.67
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.242 mm at f/1.55, with a half
field of 39.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.672 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2701 | 0.2883 | 1.546 / 56.11 | element 1, asphere |
| 2 | 3.1232 | 0.0569 | air | asphere |
| 3 | 3.3783 | 0.6681 | 1.546 / 56.11 | element 2, asphere |
| 4 | -25.4818 | 0.02 | air | asphere |
| 5 | infinity | 0.0232 | air | stop in the patent, stop |
| 6 | 3.3199 | 0.2927 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.0544 | 0.3394 | air | 6 in the patent, asphere |
| 8 | 14.3772 | 0.4469 | 1.738 / 42.02 | 7 in the patent, element 4, asphere |
| 9 | -11.5079 | 0.6185 | air | 8 in the patent, asphere |
| 10 | -5.4035 | 0.4551 | 1.744 / 44.85 | 9 in the patent, element 5, asphere |
| 11 | -2.1137 | 0.034 | air | 10 in the patent, asphere |
| 12 | -3.4294 | 0.35 | 1.666 / 20.37 | 11 in the patent, element 6, asphere |
| 13 | -3.7777 | 0.279 | air | 12 in the patent, asphere |
| 14 | -4.4742 | 0.5 | 1.546 / 56.11 | 13 in the patent, element 7, asphere |
| 15 | 2.555 | 0.6304 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.516 / 56.11 | 15 in the patent |
| 17 | infinity | 0.1675 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.3325 | 4.2125E-03 | -3.3195E-02 | -2.9426E-03 | 9.4868E-03 | -2.3601E-03 | 0 | 0 |
| 2 | -9.3359 | 5.6682E-02 | -1.1857E-01 | 7.8216E-02 | -2.3832E-02 | 2.5499E-03 | 0 | 0 |
| 3 | -17.6063 | 1.171E-01 | -9.2202E-02 | 6.4348E-02 | -8.4102E-03 | -1.4146E-02 | 7.292E-03 | -1.0767E-03 |
| 4 | 99 | -1.6973E-02 | 7.5507E-02 | -1.4263E-01 | 1.4141E-01 | -8.1925E-02 | 2.678E-02 | -3.8082E-03 |
| 6 | -14.6601 | -4.0241E-02 | 9.7083E-02 | -2.0962E-01 | 2.5267E-01 | -1.8404E-01 | 7.845E-02 | -1.4877E-02 |
| 7 | 1.0973 | -8.5142E-02 | 5.0245E-02 | -4.4159E-02 | 1.1568E-02 | 1.4104E-02 | -1.1281E-02 | 2.6108E-03 |
| 8 | -67.796 | -1.8938E-02 | -1.2362E-03 | 1.217E-02 | -6.2751E-02 | 9.0064E-02 | -6.5696E-02 | 1.9176E-02 |
| 9 | -99 | -4.5024E-02 | 1.212E-03 | -1.8146E-02 | 3.4104E-03 | 5.8017E-03 | -7.006E-03 | 2.1692E-03 |
| 10 | 0 | -4.3723E-02 | -4.5511E-02 | 8.7529E-03 | 4.6436E-03 | 5.6724E-04 | -7.9792E-04 | 7.9569E-05 |
| 11 | -0.2861 | -1.863E-01 | 3.329E-01 | -3.1158E-01 | 1.682E-01 | -4.6817E-02 | 5.7155E-03 | -1.6943E-04 |
| 12 | -21.851 | -3.454E-01 | 5.4635E-01 | -4.2615E-01 | 1.9847E-01 | -5.7028E-02 | 9.1355E-03 | -6.124E-04 |
| 13 | -0.19 | -6.6738E-02 | 7.7769E-02 | -2.4667E-02 | 3.2843E-04 | 1.3043E-03 | -2.6278E-04 | 1.7034E-05 |
| 14 | -0.0899 | -1.5037E-01 | 8.3445E-02 | -2.1394E-02 | 3.4341E-03 | -3.4939E-04 | 1.6887E-05 | 0 |
| 15 | -14.3222 | -6.4027E-02 | 2.5784E-02 | -7.7388E-03 | 1.4592E-03 | -1.7829E-04 | 1.3245E-05 | -4.5607E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.242 | mm | 0.017 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.6 | mm | 0.109 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.509 | mm | 0.0441 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.911 | mm | 0.0713 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.683 | mm | 0.0695 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.388 | mm | 0.0351 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -93.328 | mm | 0.747 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.906 | mm | 0.0232 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.672 deg | 3.582 | mm | 0.0716 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
