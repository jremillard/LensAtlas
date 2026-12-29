# Miniature camera lens, 4 elements, 4.232 mm, f/2.48

- lens: US11579410B2/table-1
- source: US11579410B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.232
- f_number: 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens assembly".
It has 4 elements and 6 aspheric surfaces. The focal length is 4.232 mm at f/2.48.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.97.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.366 | 0.7136 | 1.551 / 62.56 | element 1 |
| 2 | 1.9684 | 0.2519 | air |  |
| 3 | infinity | -0.193 | air | stop in the patent, stop |
| 4 | 1.2771 | 0.3494 | 1.536 / 56.11 | 3 in the patent, element 2, asphere |
| 5 | 1.7442 | 0.8192 | air | 4 in the patent, asphere |
| 6 | -4.2915 | 0.23 | 1.62 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | -15.7656 | 0.6708 | air | 6 in the patent, asphere |
| 8 | 5.7662 | 0.3771 | 1.536 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | 2.2676 | 0.1298 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.4887 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.1854 | -1.9839E-02 | -8.4294E-02 | 3.6992E-01 | -1.225E+00 | 1.8102E+00 | -1.0843E+00 | 0 |
| 5 | 0.8525 | -6.3613E-05 | 8.26E-02 | -6.333E-01 | 1.6688E+00 | -2.4604E+00 | 1.3448E+00 | 0 |
| 6 | -6.5115 | -4.0661E-01 | -2.8148E-01 | 2.9911E+00 | -1.3234E+01 | 2.8547E+01 | -2.8479E+01 | 8.8405E+00 |
| 7 | 1 | -3.6911E-01 | 5.7703E-01 | -1.2182E+00 | 2.5685E+00 | -3.4113E+00 | 3.1258E+00 | -1.384E+00 |
| 8 | -94.4383 | -4.873E-01 | 4.9842E-01 | -4.6301E-01 | 2.7327E-01 | -4.6194E-02 | -1.7735E-02 | 5.6537E-03 |
| 9 | -46.6667 | -1.9899E-01 | -8.2427E-02 | 3.3586E-01 | -4.2287E-01 | 2.754E-01 | -9.3482E-02 | 1.3054E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.232 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.698 | mm | 0.0456 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.055 | mm | 0.0564 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.583 | mm | 0.0767 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Field: the plots of the patent are labelled up to this height.
