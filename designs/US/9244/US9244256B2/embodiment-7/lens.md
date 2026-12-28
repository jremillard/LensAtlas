# Miniature camera lens, 5 elements, 4.4 mm, f/2.25

- lens: US9244256B2/embodiment-7
- source: US9244256B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.25
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.4 mm at f/2.25, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.208 | air | stop |
| 2 | 2.014 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | -189.507 | 0.05 | air | asphere |
| 4 | 2.953 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.85 | 0.48 | air | asphere |
| 6 | -6.004 | 0.745 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.325 | 0.326 | air | asphere |
| 8 | -0.705 | 0.32 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.184 | 0.05 | air | asphere |
| 10 | 1.226 | 0.788 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.739 | 1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.79489 | -3.4353E-03 | 2.7722E-02 | -9.6163E-02 | 9.6005E-02 | -5.2925E-02 | 0 | 0 |
| 3 | -1 | -1.004E-01 | 2.114E-01 | -3.2382E-01 | 2.0155E-01 | -5.7119E-02 | 0 | 0 |
| 4 | -56.344 | 7.4017E-02 | -1.2309E-01 | 2.7177E-01 | -4.1871E-01 | 3.2029E-01 | -9.1976E-02 | 0 |
| 5 | -5.1325 | -6.3195E-03 | 1.1751E-01 | -1.3375E-01 | 7.3454E-02 | -1.2297E-02 | 6.8297E-03 | 0 |
| 6 | -19.178 | -7.1752E-02 | -7.109E-02 | 2.0135E-01 | -2.7255E-01 | 1.4443E-01 | 0 | 0 |
| 7 | -39.284 | -3.7446E-01 | 5.6558E-01 | -8.6341E-01 | 8.7286E-01 | -4.4606E-01 | 8.9185E-02 | 0 |
| 8 | -6.1323 | -6.2888E-01 | 1.3082E+00 | -2.1868E+00 | 2.554E+00 | -1.704E+00 | 5.8703E-01 | -8.21E-02 |
| 9 | -8.1505 | -4.6076E-01 | 6.5344E-01 | -6.7532E-01 | 5.0448E-01 | -2.1969E-01 | 4.9196E-02 | -4.4239E-03 |
| 10 | -10.142 | -1.2765E-01 | 5.3443E-02 | -3.1538E-02 | 1.4469E-02 | -3.4738E-03 | 4.0861E-04 | -1.8883E-05 |
| 11 | -4.4956 | -1.0549E-01 | 4.1924E-02 | -1.5272E-02 | 3.8696E-03 | -6.1625E-04 | 5.4054E-05 | -1.9277E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.49 | mm | 0.0679 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.51 | mm | 0.0521 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
