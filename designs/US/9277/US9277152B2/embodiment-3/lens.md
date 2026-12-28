# Miniature camera lens, 6 elements, 3.53 mm, f/2.4

- lens: US9277152B2/embodiment-3
- source: US9277152B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.4
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.53 mm at f/2.4, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.123 | air | stop |
| 2 | 1.79 | 0.348 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.223 | 0.1 | air | asphere |
| 4 | 1.471 | 0.387 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.125 | 0.152 | air | asphere |
| 6 | 16.25 | 0.44 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.914 | 0.222 | air | asphere |
| 8 | -5.18 | 0.45 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.93 | 0.226 | air | asphere |
| 10 | 58.775 | 0.37 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.864 | 0.094 | air | asphere |
| 12 | 1.935 | 0.829 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.465 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.9082 | 6.2781E-02 | 1.0099E-01 | -4.597E-01 | 5.8586E-01 | -3.5217E-01 | 0 | 0 |
| 3 | -1.697 | -4.4471E-01 | 9.026E-01 | -1.8162E+00 | 1.9574E+00 | -9.2058E-01 | 0 | 0 |
| 4 | 0.2466 | -4.7464E-01 | 7.6312E-01 | -1.5016E+00 | 1.7605E+00 | -1.076E+00 | 1.9015E-01 | 0 |
| 5 | 8.9779 | -3.2447E-01 | 3.1167E-02 | 2.9037E-01 | -6.3426E-01 | 6.4684E-01 | -3.8803E-01 | 0 |
| 6 | -10 | -3.0571E-01 | 5.8184E-02 | 2.7453E-01 | -3.8833E-02 | -2.6334E-01 | 1.2308E-01 | 0 |
| 7 | -4.579 | -7.1066E-02 | 3.404E-02 | 1.3334E-01 | -1.5601E-01 | 3.1765E-02 | 2.5121E-02 | 0 |
| 8 | -8.5264 | 9.0812E-02 | -4.3788E-02 | 3.5768E-01 | -7.4388E-01 | 6.1569E-01 | -1.9808E-01 | 0 |
| 9 | -10 | -1.2027E-01 | 2.7337E-01 | -2.1122E-01 | 1.1327E-01 | -3.779E-02 | 2.6417E-03 | 0 |
| 10 | -10 | 1.4427E-01 | -2.4025E-01 | 1.4687E-01 | -4.544E-02 | -6.8289E-03 | 4.9654E-03 | 0 |
| 11 | 1.2262 | 1.3188E-01 | -3.162E-01 | 2.9027E-01 | -1.7025E-01 | 6.0336E-02 | -1.1895E-02 | 1.023E-03 |
| 12 | -1.7774 | -1.8063E-01 | 3.1558E-02 | 1.8119E-02 | -1.0389E-02 | 2.2099E-03 | -2.1136E-04 | 6.7471E-06 |
| 13 | -1.0177 | -2.1262E-01 | 1.0127E-01 | -4.24E-02 | 1.2904E-02 | -2.4324E-03 | 2.4701E-04 | -1.0299E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.15 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.39 | mm | 0.0431 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.77 | mm | 0.0782 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -29.35 | mm | 0.235 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
