# Miniature camera lens, 7 elements, 4.76 mm, f/1.62

- lens: US10948695B2/embodiment-9
- source: US10948695B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.62
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.76 mm at f/1.62, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.653 | air | stop |
| 2 | 1.917 | 0.617 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.769 | 0.035 | air | asphere |
| 4 | 2.2 | 0.24 | 1.669 / 19.5 | element 2, asphere |
| 5 | 1.567 | 0.128 | air | asphere |
| 6 | 2.61 | 0.613 | 1.544 / 56 | element 3, asphere |
| 7 | 14.248 | 0.193 | air | asphere |
| 8 | infinity | 0.286 | air |  |
| 9 | 49.295 | 0.34 | 1.669 / 19.5 | element 4, asphere |
| 10 | 14.102 | 0.242 | air | asphere |
| 11 | 108.909 | 0.33 | 1.639 / 23.5 | element 5, asphere |
| 12 | -40.37 | 0.18 | air | asphere |
| 13 | 5.666 | 0.431 | 1.614 / 26 | element 6, asphere |
| 14 | 5.249 | 0.254 | air | asphere |
| 15 | 2.869 | 0.635 | 1.534 / 55.9 | element 7, asphere |
| 16 | 1.804 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.063273 | 2.2875E-03 | -3.2715E-03 | 8.3099E-03 | -1.0134E-02 | 5.1818E-03 | -1.1249E-03 | 0 |
| 3 | 3.8324 | -6.1223E-02 | 2.0898E-01 | -2.8649E-01 | 1.999E-01 | -7.754E-02 | 1.6173E-02 | -1.5483E-03 |
| 4 | 0.18223 | -1.6416E-01 | 3.0095E-01 | -4.0017E-01 | 2.9631E-01 | -1.249E-01 | 2.9104E-02 | -3.0214E-03 |
| 5 | -0.16364 | -1.4514E-01 | 1.5886E-01 | -1.6704E-01 | 8.8008E-02 | -1.8869E-02 | 3.2879E-04 | 0 |
| 6 | 0.50349 | -1.6194E-02 | 3.6136E-02 | -1.9676E-02 | 1.3009E-03 | 2.3232E-03 | 2.9265E-04 | 0 |
| 7 | 10.96 | -1.1435E-02 | 5.613E-02 | -1.6435E-01 | 2.7122E-01 | -2.3605E-01 | 1.0376E-01 | -1.747E-02 |
| 9 | 0 | -9.4486E-02 | 1.4678E-01 | -4.3962E-01 | 6.9866E-01 | -6.3862E-01 | 3.0636E-01 | -6.0061E-02 |
| 10 | -1.5038 | -9.0183E-02 | 1.1393E-01 | -2.3752E-01 | 2.6715E-01 | -1.7727E-01 | 6.239E-02 | -8.6624E-03 |
| 11 | 0 | -5.6893E-02 | 8.6151E-02 | -1.3821E-01 | 1.2255E-01 | -6.8417E-02 | 1.9178E-02 | -1.9865E-03 |
| 12 | 0 | 3.9588E-03 | -1.1128E-01 | 1.3659E-01 | -8.8101E-02 | 3.0645E-02 | -5.3498E-03 | 3.6643E-04 |
| 13 | -0.6261 | 1.0229E-01 | -2.5248E-01 | 2.213E-01 | -1.2876E-01 | 4.5953E-02 | -9.3433E-03 | 9.9131E-04 |
| 14 | -0.37242 | 2.6007E-02 | -7.0933E-02 | 4.1449E-02 | -1.6529E-02 | 4.3068E-03 | -6.6656E-04 | 5.4931E-05 |
| 15 | -1 | -2.4422E-01 | 9.457E-02 | -2.0575E-02 | 2.8087E-03 | -2.4037E-04 | 1.2535E-05 | -4.0906E-07 |
| 16 | -1 | -2.092E-01 | 9.5829E-02 | -3.6625E-02 | 9.7764E-03 | -1.6615E-03 | 1.6926E-04 | -9.3714E-06 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | -4.2599E-05 |
| 14 | -1.845E-06 |
| 15 | 8.5237E-09 |
| 16 | 2.1616E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.4 | mm | 0.0512 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.6 | mm | 0.0768 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.65 | mm | 0.237 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 46.16 | mm | 0.369 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -190.87 | mm | 1.53 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.49 | mm | 0.0919 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
