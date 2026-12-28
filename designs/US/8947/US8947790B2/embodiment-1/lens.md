# Miniature camera lens, 5 elements, 3.65 mm, f/2.01

- lens: US8947790B2/embodiment-1
- source: US8947790B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.01
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.65 mm at f/2.01, with a half field of
39 degrees.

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
| 1 | infinity | -0.343 | air | stop |
| 2 | 1.406 | 0.485 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.446 | 0.044 | air | asphere |
| 4 | 1.928 | 0.236 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.011 | 0.488 | air | asphere |
| 6 | -6.165 | 0.36 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.71 | 0.514 | air | asphere |
| 8 | -14.066 | 0.326 | 1.64 / 23.3 | element 4, asphere |
| 9 | 22.835 | 0.08 | air | asphere |
| 10 | 1.764 | 0.909 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.461 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.016692 | -8.4424E-03 | 1.0176E-01 | -2.4174E-01 | 3.2567E-01 | -1.9644E-01 | 4.5306E-02 | 5.0001E-11 |
| 3 | -29.895 | -1.0637E-01 | -1.1492E-01 | 8.1258E-01 | -1.3854E+00 | 1.2127E+00 | -4.8494E-01 | -3.1864E-11 |
| 4 | -7.8868 | -2.4596E-01 | 5.2906E-02 | 7.0224E-01 | -1.1871E+00 | 9.4909E-01 | -3.8949E-01 | 2.8185E-11 |
| 5 | -1.1563 | -4.7355E-02 | -1.1556E-02 | 3.1143E-01 | -3.5347E-02 | -3.316E-01 | 2.9033E-01 | -1.1774E-11 |
| 6 | -11.015 | -9.8092E-02 | -2.0964E-01 | -1.5121E-01 | 2.0761E+00 | -5.0602E+00 | 5.2835E+00 | -1.9217E+00 |
| 7 | -4.9641 | -9.1184E-02 | -6.9113E-02 | -5.8524E-01 | 1.9208E+00 | -2.652E+00 | 1.7493E+00 | -4.1858E-01 |
| 8 | 4.8928 | 3.6616E-01 | -6.3253E-01 | 5.8376E-01 | -3.928E-01 | 1.5517E-01 | -3.0629E-02 | 2.3466E-03 |
| 9 | -8.2426 | 1.524E-01 | -1.8488E-01 | 9.2118E-02 | -3.7993E-02 | 1.221E-02 | -2.1742E-03 | 1.5075E-04 |
| 10 | -3.5722 | -3.2968E-01 | 2.0156E-01 | -7.2026E-02 | 1.6716E-02 | -2.4316E-03 | 1.9957E-04 | -7.0281E-06 |
| 11 | -3.6379 | -1.5137E-01 | 8.4458E-02 | -3.8323E-02 | 1.1308E-02 | -1.9643E-03 | 1.795E-04 | -6.604E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.56 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.28 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.56 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 267.91 | mm | 2.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 274.329): element is nearly afocal; the radii printed
  to 3 decimals give 274.3, within their rounding of 267.91.
