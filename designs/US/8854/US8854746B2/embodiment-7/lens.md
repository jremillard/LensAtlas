# Miniature camera lens, 5 elements, 3.81 mm, f/2.08

- lens: US8854746B2/embodiment-7
- source: US8854746B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.08
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.08, with a
half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.228 | air | stop |
| 2 | 1.544 | 0.568 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.463 | 0.35 | air | asphere |
| 4 | -3.063 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -100 | 0.041 | air | asphere |
| 6 | infinity | 0.08 | air |  |
| 7 | 3.036 | 0.59 | 1.544 / 55.9 | element 3, asphere |
| 8 | -5.182 | 0.346 | air | asphere |
| 9 | -0.878 | 0.445 | 1.634 / 23.8 | element 4, asphere |
| 10 | -1.134 | 0.05 | air | asphere |
| 11 | 1.953 | 0.751 | 1.634 / 23.8 | element 5, asphere |
| 12 | 1.501 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.9282 | 1.3527E-01 | -5.725E-02 | 8.6064E-02 | -1.9452E-01 | 2.4712E-01 | -1.4672E-01 | 0 |
| 3 | -1 | -3.4006E-02 | -3.401E-02 | -1.9376E-02 | 3.178E-02 | -1.5873E-01 | 9.3581E-02 | 0 |
| 4 | 2.683 | -1.4691E-01 | 2.5137E-01 | -2.4743E-01 | 3.6086E-01 | -5.0342E-01 | 2.8811E-01 | 0 |
| 5 | 20 | -3.3391E-01 | 5.9594E-01 | -5.5588E-01 | 5.5907E-01 | -4.4146E-01 | 1.9053E-01 | 0 |
| 7 | -39.77 | -1.3237E-01 | -3.2488E-02 | 1.3786E-01 | -1.5922E-01 | 8.6774E-03 | 0 | 0 |
| 8 | 16.132 | 2.1204E-02 | -2.1503E-01 | 1.5835E-01 | -5.739E-02 | 3.1625E-03 | 0 | 0 |
| 9 | -4.3925 | -1.2459E-01 | -1.8947E-01 | 1.7594E-01 | 9.437E-02 | -1.0733E-01 | 2.0486E-02 | 0 |
| 10 | -6.4166 | -4.1211E-01 | 4.7048E-01 | -4.9709E-01 | 3.781E-01 | -1.4296E-01 | 1.9974E-02 | 0 |
| 11 | -4.6622 | -3.5262E-01 | 2.334E-01 | -1.2218E-01 | 3.5698E-02 | -5.7084E-03 | 5.6094E-04 | -2.63E-05 |
| 12 | -5.8871 | -1.3814E-01 | 7.1013E-02 | -3.0015E-02 | 8.102E-03 | -1.337E-03 | 1.199E-04 | -4.3115E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.93 | mm | 0.151 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.92 | mm | 0.231 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
