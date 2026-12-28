# Miniature camera lens, 6 elements, 3.86 mm, f/2.05

- lens: US9279960B2/embodiment-2
- source: US9279960B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.05
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.86 mm at f/2.05, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.247 | air | stop |
| 2 | 1.749 | 0.67 | 1.542 / 62.9 | element 1, asphere |
| 3 | -53.563 | 0.05 | air | asphere |
| 4 | 4.255 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.088 | 0.529 | air | asphere |
| 6 | 6.965 | 0.234 | 1.65 / 21.4 | element 3, asphere |
| 7 | 5.466 | 0.26 | air | asphere |
| 8 | -5.053 | 0.477 | 1.544 / 55.9 | element 4, asphere |
| 9 | -6.62 | 0.05 | air | asphere |
| 10 | -14.291 | 0.504 | 1.544 / 55.9 | element 5, asphere |
| 11 | -7.55 | 0.05 | air | asphere |
| 12 | 1.304 | 0.8 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.19 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.7558 | -3.063E-02 | 1.9481E-02 | -1.136E-01 | 1.4482E-01 | -1.0789E-01 | 2.2528E-02 | 0 |
| 3 | -1 | -3.2164E-02 | 3.5778E-02 | 3.3874E-03 | -1.7331E-01 | 1.8059E-01 | -6.0637E-02 | 0 |
| 4 | -1 | -6.5333E-02 | 1.3542E-01 | -2.241E-02 | -2.2365E-01 | 2.5345E-01 | -7.8756E-02 | 0 |
| 5 | -2.6405 | -1.2474E-02 | 8.0206E-02 | 6.4539E-02 | -2.1905E-01 | 1.9098E-01 | -4.7777E-02 | 0 |
| 6 | -1 | -9.3645E-02 | -1.6681E-01 | 3.7163E-01 | -5.7632E-01 | 4.7025E-01 | -1.7632E-01 | 1.962E-02 |
| 7 | 1 | -6.1142E-02 | -1.8384E-01 | 3.5694E-01 | -4.1168E-01 | 2.6565E-01 | -8.7266E-02 | 1.2793E-02 |
| 8 | 0.51913 | -1.1385E-01 | 1.0791E-01 | -3.9088E-02 | 8.3081E-03 | -5.4589E-04 | -1.6071E-04 | 0 |
| 9 | 3 | -1.8283E-01 | 1.3917E-01 | -1.4963E-01 | 1.3217E-01 | -5.7678E-02 | 1.1907E-02 | -9.6409E-04 |
| 10 | 3 | 2.9239E-01 | -3.9498E-01 | 2.8055E-01 | -1.2515E-01 | 2.9804E-02 | -2.8058E-03 | 0 |
| 11 | 2.7581 | 2.1255E-01 | -2.0958E-01 | 1.1026E-01 | -3.9929E-02 | 9.3291E-03 | -1.2328E-03 | 6.8737E-05 |
| 12 | -2.1789 | -1.7642E-01 | 2.3637E-02 | 1.6388E-02 | -7.2913E-03 | 1.2733E-03 | -1.0683E-04 | 3.5595E-06 |
| 13 | -2.381 | -1.2605E-01 | 4.7793E-02 | -1.3923E-02 | 2.9349E-03 | -3.8389E-04 | 2.6875E-05 | -7.6675E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.68 | mm | 0.0534 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.63 | mm | 0.333 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -43.94 | mm | 0.352 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.66 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.01 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
