# Miniature camera lens, 5 elements, 2.87 mm, f/2.6

- lens: USRE46747E/embodiment-6
- source: USRE46747E
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.6
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.87 mm at f/2.6, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.07869 | 0.424 | 1.544 / 55.9 | element 1, asphere |
| 2 | -32.975 | -0.006 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | -71.4286 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.37417 | 0.192 | air | asphere |
| 6 | 8.407 | 0.314 | 1.544 / 55.9 | element 3, asphere |
| 7 | -34.3936 | 0.305 | air | asphere |
| 8 | -1.30033 | 0.272 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.01325 | 0.03 | air | asphere |
| 10 | 1.3145 | 0.78 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.15208 | 0.4 | air | asphere |
| 12 | infinity | 0.15 | 1.516 / 64.1 |  |
| 13 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.359454 | -3.4204E-02 | 2.76864E-02 | -8.20722E-01 | 7.92109E-01 | -2.11137E+00 | 6.5942E-01 | 0 |
| 2 | -1 | -3.59393E-01 | 1.06309E+00 | -2.68042E+00 | 2.18211E+00 | -4.24482E-01 | -1.61826E-01 | 0 |
| 4 | 0 | -2.61149E-01 | 2.20847E+00 | -4.6008E+00 | 5.04622E+00 | -4.21843E-01 | 2.70839E-01 | 0 |
| 5 | 2.3237 | -9.54178E-02 | 1.69539E+00 | -3.0473E+00 | 4.14315E+00 | -1.72994E-01 | 1.9208E-01 | 0 |
| 6 | -30 | -4.07777E-01 | -4.62508E-03 | 1.23933E+00 | -1.24872E+00 | -3.03682E+00 | 5.86777E+00 | -3.70015E+00 |
| 7 | 3 | -1.66431E-01 | -5.15883E-01 | 1.03001E+00 | -1.01121E-01 | -8.08239E-02 | -6.63675E-01 | 0 |
| 8 | -18.6979 | 2.73519E-01 | -1.53053E+00 | 1.85234E+00 | -9.12899E-01 | 2.7468E-01 | -2.77521E-01 | 2.36114E-02 |
| 9 | 0.346619 | 2.23431E-01 | -4.85894E-01 | 1.23076E-01 | 3.83642E-01 | -9.03108E-02 | -3.17706E-01 | 1.68134E-01 |
| 10 | -19.2615 | -3.53679E-01 | 1.91012E-01 | -5.24341E-02 | 9.74909E-03 | 5.16568E-03 | -3.02811E-03 | 3.15619E-04 |
| 11 | -7.83557 | -1.33232E-01 | 7.22731E-02 | -3.47368E-02 | 1.05131E-02 | -2.16016E-03 | 2.27599E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.59 | mm | 0.0287 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.45 | mm | 0.0996 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.75 | mm | 0.198 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
