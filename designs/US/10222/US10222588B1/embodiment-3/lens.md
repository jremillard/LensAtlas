# Miniature camera lens, 7 elements, 4.056 mm, f/2.3

- lens: US10222588B1/embodiment-3
- source: US10222588B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.056
- f_number: 2.3
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.056 mm at f/2.3, with a half field of
37.51 degrees.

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
- Half field: 37.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 4.153 | 0.18 | 1.7225 / 29.23 | 1 in the patent, element 1, asphere |
| 3 | 1.78 | 0.102 | air | 2 in the patent, asphere |
| 4 | 2.496 | 0.798 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -10.289 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.7 | 0.318 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.157 | 0.515 | air | 6 in the patent, asphere |
| 8 | 9.856 | 0.465 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.377 | 0.26 | air | 8 in the patent, asphere |
| 10 | -21.814 | 1.049 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.092 | 0.02 | air | 10 in the patent, asphere |
| 12 | 7.211 | 0.519 | 1.7 / 54 | 11 in the patent, element 6, asphere |
| 13 | 5.231 | 0.1 | air | 12 in the patent, asphere |
| 14 | 4.75 | 0.364 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.2 | 1.154 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.848 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.182 | -3.0617E-02 | 5.8715E-03 | 1.5586E-02 | 1.0091E-03 | -1.0456E-02 | 5.2544E-03 |
| 3 | -2.4037 | -1.6965E-02 | 5.6386E-03 | 1.3078E-02 | 7.2853E-03 | -9.8778E-03 | 7.2062E-03 |
| 4 | -2.6885 | -1.7267E-02 | -4.1234E-02 | -1.9708E-02 | 7.8076E-03 | 1.5841E-02 | -2.4902E-02 |
| 5 | 74.132 | -6.5918E-02 | -1.9074E-02 | -1.0554E-02 | 2.0212E-03 | 4.1735E-03 | -2.9608E-03 |
| 6 | 0 | -5.4877E-03 | 4.6212E-03 | 1.8346E-03 | -5.1688E-03 | 6.9917E-04 | 7.297E-04 |
| 7 | 0 | 1.396E-03 | 7.0744E-03 | 3.8033E-03 | -1.2936E-03 | -4.3633E-03 | 1.4417E-04 |
| 8 | -7.5333 | -1.1213E-01 | -1.2613E-02 | -8.2076E-03 | 9.0521E-03 | 6.4777E-03 | 6.1286E-04 |
| 9 | 7.3233 | -7.1716E-02 | -2.965E-03 | -5.3523E-04 | -1.3422E-03 | 1.6838E-04 | 0 |
| 10 | -52.798 | 2.7269E-03 | 1.5047E-02 | -8.4676E-03 | -4.882E-05 | 4.3981E-04 | 0 |
| 11 | -3.0336 | -6.8034E-02 | 1.6601E-02 | -1.5942E-03 | 1.023E-03 | 0 | 0 |
| 12 | 6.5263 | -1.8104E-02 | 2.2929E-03 | 1.3835E-04 | -4.9246E-05 | 0 | 0 |
| 13 | -1.6684 | -2.4386E-03 | -2.918E-04 | -6.2859E-05 | -1.2553E-05 | 0 | 0 |
| 14 | -1.3945 | -4.1489E-04 | -2.3426E-04 | -2.02E-05 | -2.1476E-06 | 0 | 0 |
| 15 | -5.0398 | -6.9526E-03 | 2.2304E-03 | -2.006E-04 | 1.2989E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.056 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.426 | mm | 0.0354 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.464 | mm | 0.172 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.033 | mm | 0.0963 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.104 | mm | 0.0168 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -30.408 | mm | 0.243 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.103 | mm | 0.0248 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 21.7154): printed 21.464 against 21.716 from the
  table, about 0.9% off on a low-Abbe element, as if f was computed at another wavelength than the d
  line.
- **Doubtful value** `f_element4` (calculated -12.1429): printed -12.033 against -12.143 from the
  table, about 0.9% off on a low-Abbe element, as if f was computed at another wavelength than the d
  line.
