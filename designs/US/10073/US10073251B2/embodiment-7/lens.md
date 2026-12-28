# Miniature camera lens, 6 elements, 3.67 mm, f/2.05

- lens: US10073251B2/embodiment-7
- source: US10073251B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.05
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.67 mm at f/2.05, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.132 | air | stop |
| 2 | 2.43 | 0.528 | 1.545 / 56 | element 1, asphere |
| 3 | -12.019 | 0.06 | air | asphere |
| 4 | -50.998 | 0.232 | 1.671 / 19.5 | element 2, asphere |
| 5 | 14.806 | 0.518 | air | asphere |
| 6 | -81.93 | 0.245 | 1.671 / 19.5 | element 3, asphere |
| 7 | 7.034 | 0.047 | air | asphere |
| 8 | -8.288 | 0.823 | 1.544 / 55.9 | element 4, asphere |
| 9 | -5.548 | 0.044 | air | asphere |
| 10 | 1.674 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.97 | 0.597 | air | asphere |
| 12 | 1.895 | 0.377 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.939 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1155 | -1.6657E-02 | -1.1859E-02 | -3.143E-02 | 6.1536E-02 | -6.7283E-02 | 1.6876E-02 | 0 |
| 3 | -47.243 | -1.3906E-01 | 2.6325E-01 | -3.0029E-01 | 1.3885E-01 | -7.5415E-02 | 1.781E-02 | 0 |
| 4 | 73.875 | -1.7668E-01 | 4.0673E-01 | -4.9964E-01 | 2.404E-01 | -6.3936E-02 | -3.4794E-02 | 0 |
| 5 | -73.227 | -1.2555E-01 | 1.4886E-01 | -1.7672E-01 | 2.8455E-02 | -5.354E-04 | 0 | 0 |
| 6 | 90 | -3.3319E-01 | 5.3696E-02 | 9.8471E-02 | -3.111E-02 | 0 | 0 | 0 |
| 7 | 22.635 | -2.5915E-01 | 2.9475E-02 | 2.5566E-01 | -3.9821E-01 | 3.4761E-01 | -1.4989E-01 | 2.4176E-02 |
| 8 | -43.993 | 3.129E-02 | 2.9494E-02 | -7.0898E-02 | 4.4661E-02 | -8.6921E-03 | 0 | 0 |
| 9 | 7.3715 | -2.9381E-01 | 3.6893E-01 | -2.8121E-01 | 1.3051E-01 | -3.6162E-02 | 4.7152E-03 | 0 |
| 10 | -9.6041 | 1.3485E-01 | -1.5391E-01 | 6.1743E-02 | -1.5837E-02 | 1.1798E-03 | 1.6447E-04 | 0 |
| 11 | 4.1295 | 3.1327E-01 | -3.913E-01 | 2.4029E-01 | -9.5948E-02 | 2.3631E-02 | -3.1427E-03 | 1.7025E-04 |
| 12 | -0.44084 | -3.8979E-01 | 2.1273E-01 | -1.1162E-01 | 4.3363E-02 | -9.9461E-03 | 1.2082E-03 | -6.1233E-05 |
| 13 | -3.4853 | -1.8172E-01 | 1.061E-01 | -4.6556E-02 | 1.3199E-02 | -2.1957E-03 | 1.9377E-04 | -7.0011E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.08 | mm | 0.137 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.65 | mm | 0.0772 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.91 | mm | 0.223 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.14 | mm | 0.0331 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
