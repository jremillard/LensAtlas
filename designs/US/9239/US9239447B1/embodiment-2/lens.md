# Miniature camera lens, 6 elements, 3.98 mm, f/2.25

- lens: US9239447B1/embodiment-2
- source: US9239447B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 2.25
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.98 mm at f/2.25, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.292 | air | stop |
| 2 | 1.496 | 0.617 | 1.535 / 55.7 | element 1, asphere |
| 3 | -54.298 | 0.05 | air | asphere |
| 4 | 12.529 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.516 | 0.685 | air | asphere |
| 6 | 4.319 | 0.251 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.784 | 0.245 | air | asphere |
| 8 | -5.854 | 0.496 | 1.544 / 55.9 | element 4, asphere |
| 9 | -8.311 | 0.04 | air | asphere |
| 10 | 7.409 | 0.308 | 1.535 / 55.7 | element 5, asphere |
| 11 | 9.136 | 0.04 | air | asphere |
| 12 | 1.457 | 0.767 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.306 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.014407 | 5.0801E-03 | 1.4747E-03 | 2.6373E-02 | -6.4353E-02 | 8.7012E-02 | -4.8978E-02 | -1.0405E-04 |
| 3 | -1 | 4.6287E-03 | 5.616E-02 | -3.9196E-02 | -7.5029E-02 | 5.2762E-02 | -1.6556E-02 | 3.8942E-04 |
| 4 | 3 | -3.7512E-02 | 1.1372E-01 | -8.5928E-02 | -9.6609E-02 | 9.9823E-02 | -1.6664E-02 | -5.3943E-04 |
| 5 | -11.013 | 6.8583E-02 | 6.6117E-02 | -1.1675E-01 | 2.4266E-01 | -3.0976E-01 | 1.9883E-01 | -3.9968E-04 |
| 6 | 3 | -1.2159E-01 | -4.5603E-02 | 1.5637E-01 | -2.5202E-01 | 1.681E-01 | -4.0399E-02 | -2.6875E-03 |
| 7 | -19.597 | -3.9401E-02 | -2.1806E-01 | 4.6308E-01 | -5.4856E-01 | 3.6961E-01 | -1.3196E-01 | 1.9623E-02 |
| 8 | -19.872 | 1.5387E-03 | -3.0147E-01 | 4.2122E-01 | -2.4358E-01 | 7.6153E-02 | -1.5066E-02 | 1.6533E-03 |
| 9 | 2.9413 | -4.7618E-01 | 4.6516E-01 | -3.5261E-01 | 2.4524E-01 | -1.0697E-01 | 2.3787E-02 | -2.0834E-03 |
| 10 | -4.3467 | -6.3909E-02 | -1.5279E-01 | 2.2161E-01 | -1.3142E-01 | 3.9082E-02 | -5.7009E-03 | 3.2435E-04 |
| 11 | -19.164 | 2.0035E-01 | -3.9777E-01 | 2.8064E-01 | -1.0728E-01 | 2.3318E-02 | -2.7291E-03 | 1.3482E-04 |
| 12 | -8.1916 | -1.3694E-01 | -1.4176E-02 | 3.1261E-02 | -9.9336E-03 | 1.483E-03 | -1.1055E-04 | 3.3033E-06 |
| 13 | -4.221 | -1.2122E-01 | 4.7816E-02 | -1.1983E-02 | 1.5277E-03 | -8.7662E-05 | 2.284E-06 | -7.8266E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.97 | mm | 0.0398 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -58.41 | mm | 0.467 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -39.18 | mm | 0.313 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 68.96 | mm | 0.552 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 30.82 | mm | 0.247 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
