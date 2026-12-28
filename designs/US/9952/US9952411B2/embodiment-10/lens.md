# Miniature camera lens, 6 elements, 3.69 mm, f/2.05

- lens: US9952411B2/embodiment-10
- source: US9952411B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.05
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.69 mm at f/2.05, with a half field
of 37.8 degrees.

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
| 1 | 2.009 | 0.545 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.276 | 0.104 | air | asphere |
| 3 | infinity | -0.03 | air | stop |
| 4 | 1.397 | 0.246 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.326 | 0.271 | air | asphere |
| 6 | 15.604 | 0.652 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.748 | 0.186 | air | asphere |
| 8 | -1.286 | 0.373 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.511 | 0.05 | air | asphere |
| 10 | 1.676 | 0.27 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.919 | 0.523 | air | asphere |
| 12 | 1.857 | 0.506 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.238 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.94407 | 3.0777E-02 | 1.8068E-02 | 4.1582E-02 | -5.2844E-02 | 3.6383E-02 | 0 | 0 |
| 2 | 2.8512 | -4.4676E-01 | 1.3437E+00 | -2.2546E+00 | 2.1341E+00 | -8.5359E-01 | 0 | 0 |
| 4 | -0.65533 | -6.3042E-01 | 1.2369E+00 | -1.913E+00 | 1.6758E+00 | -7.2522E-01 | 0 | 0 |
| 5 | -2.6135 | -2.0811E-01 | 2.4731E-01 | -2.9877E-02 | -4.6744E-01 | 5.1092E-01 | -2.0727E-01 | 0 |
| 6 | 3 | -7.4247E-02 | 3.9923E-02 | -2.1904E-01 | 4.0888E-01 | -5.2953E-01 | 1.8045E-01 | 0 |
| 7 | 3 | -1.5479E-01 | -4.1921E-02 | 1.4306E-01 | -1.3351E-01 | 3.4684E-02 | -5.0428E-03 | 0 |
| 8 | -3.5404 | -2.0544E-01 | -2.6309E-02 | 5.8376E-01 | -7.68E-01 | 4.8358E-01 | -1.246E-01 | 0 |
| 9 | -0.093943 | -2.6928E-01 | 3.6489E-01 | -2.2565E-01 | 1.02E-01 | -2.7055E-02 | 3.5699E-03 | 0 |
| 10 | -9.8789 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -10 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.913 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.29 | mm | 0.0663 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 109.85 | mm | 0.879 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.16 | mm | 0.0413 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.59 | mm | 0.0767 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
