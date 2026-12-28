# Miniature camera lens, 5 elements, 2.966 mm, f/1.8

- lens: US9933599B2/embodiment-7
- source: US9933599B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.966
- f_number: 1.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.966 mm at
f/1.8, with a half field of 44 degrees.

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
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.097898 | air | stop |
| 2 | 2.13535 | 0.391231 | 1.565 / 58 | element 1, asphere |
| 3 | 5.09606 | 0.334537 | air | asphere |
| 4 | 2.9345 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.33906 | 0.145155 | air | asphere |
| 6 | 2.36896 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.52619 | 0.202555 | air | asphere |
| 8 | -1.97907 | 0.894149 | 1.565 / 58 | element 4, asphere |
| 9 | -0.83421 | 0.05 | air | asphere |
| 10 | 1.55877 | 0.390135 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.74994 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.942238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.99186 | -1.64815E-02 | 9.21523E-03 | -7.06433E-02 | -5.55626E-02 | 2.12035E-01 | -1.90279E-01 |
| 3 | -21.944368 | -5.08134E-02 | -5.7342E-02 | -3.77935E-02 | 1.94906E-02 | -3.49577E-02 | -1.26774E-03 |
| 4 | -29.143172 | -2.11536E-02 | -1.33236E-01 | -7.41011E-02 | -5.94791E-03 | -5.78994E-02 | 4.79431E-02 |
| 5 | -22.432959 | -1.41374E-02 | -3.59735E-02 | -1.31099E-01 | 7.55584E-02 | -1.56888E-02 | -4.46947E-03 |
| 6 | -21.274909 | -7.28374E-02 | -1.49932E-01 | -3.64658E-02 | 1.81016E-01 | -8.70499E-02 | 1.09262E-02 |
| 7 | -4.914206 | -7.74476E-02 | -9.56477E-02 | 1.73302E-02 | 3.99495E-02 | 4.3705E-03 | -8.13168E-03 |
| 8 | -12.001245 | -4.36886E-03 | 5.92608E-02 | -1.94628E-02 | -1.27319E-02 | 1.56128E-02 | -4.0137E-03 |
| 9 | -3.752271 | -1.31567E-01 | 2.6888E-02 | 9.45808E-03 | -4.61711E-04 | 9.98878E-04 | 2.87577E-04 |
| 10 | -0.463748 | -2.34868E-01 | 3.4136E-02 | 4.83975E-03 | -4.48629E-03 | -2.63671E-04 | 2.76473E-04 |
| 11 | -4.148617 | -9.42027E-02 | 2.18852E-02 | -3.40418E-03 | -5.1001E-05 | 6.4995E-05 | -3.9529E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96579 | mm | 0.0119 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.1889 | mm | 0.0495 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.2852 | mm | 0.162 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.3078 | mm | 0.0825 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.98381 | mm | 0.0159 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.72553 | mm | 0.0218 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 10.3974): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
