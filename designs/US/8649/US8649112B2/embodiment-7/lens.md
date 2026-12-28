# Miniature camera lens, 5 elements, 4.77 mm, f/2.7

- lens: US8649112B2/embodiment-7
- source: US8649112B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.7
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.77 mm at f/2.7, with a half field of 30.4
degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.35104 | 0.741 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.2907 | 0.084 | air | asphere |
| 4 | -2.60342 | 0.418 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.7581 | 0.312 | air | asphere |
| 6 | 5.7048 | 0.255 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.2754 | 0.564 | air | asphere |
| 8 | -0.63088 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.96 | 0.05 | air | asphere |
| 10 | 4.2818 | 1 | 1.53 / 55.8 | element 5, asphere |
| 11 | -12.8642 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0124571 | -1.74239E-02 | -2.61747E-02 | 8.88595E-04 | -1.68459E-02 | -6.90132E-02 | 0 | 0 |
| 3 | 0 | -8.58005E-02 | -2.71883E-02 | -3.29177E-02 | -1.98644E-02 | 7.20661E-03 | 0 | 0 |
| 4 | -1 | 1.11158E-01 | 7.25415E-02 | 2.16986E-02 | -6.08346E-02 | 3.99127E-02 | 0 | 0 |
| 5 | -23.042 | 9.87563E-02 | 2.14071E-01 | -2.35253E-01 | 2.51174E-01 | 7.39588E-02 | 0 | 0 |
| 6 | -23.5842 | -1.8502E-01 | -1.36485E-01 | -2.36569E-02 | -6.99553E-02 | -6.13482E-02 | 1.97016E-02 | -3.63782E-02 |
| 7 | -68.5996 | -8.26415E-02 | -8.2335E-02 | -6.58623E-03 | 1.30651E-02 | 3.08508E-02 | 0 | 0 |
| 8 | -1.305 | 2.8492E-01 | -8.48789E-02 | -2.09619E-02 | 1.45297E-02 | 3.59334E-03 | 0 | 0 |
| 9 | -1.10333 | 1.55988E-01 | -4.20303E-03 | -9.13746E-03 | -5.71201E-03 | 1.53745E-03 | 0 | 0 |
| 10 | -100 | -7.6187E-02 | 1.08369E-02 | -1.30472E-03 | 2.8917E-04 | 3.77172E-06 | 0 | 0 |
| 11 | 0 | -2.87242E-02 | -2.09426E-03 | -4.64244E-04 | 2.44926E-04 | -2.58287E-05 | -1.80237E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.21 | mm | 0.122 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.67 | mm | 0.229 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
