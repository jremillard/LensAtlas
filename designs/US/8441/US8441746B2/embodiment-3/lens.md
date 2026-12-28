# Wide-angle lens, 6 elements, 1.35 mm, f/2.4

- lens: US8441746B2/embodiment-3
- source: US8441746B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.4
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide angle photographic lens
assembly". It has 6 elements and 10 aspheric surfaces. The focal length is 1.35 mm at f/2.4, with a
half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.61 | 1.17 | 1.804 / 46.6 | element 1 |
| 2 | 2.684 | 2.402 | air |  |
| 3 | -4.0586 | 2.9 | 1.621 / 24.4 | element 2, asphere |
| 4 | -1.1747 | 0.1 | air | asphere |
| 5 | infinity | 0.133 | air | stop |
| 6 | -1.23782 | 0.45 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.53388 | 0.1 | air | asphere |
| 8 | 1.05523 | 1.118 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.83583 | 0.107 | air | asphere |
| 10 | -0.69604 | 0.367 | 1.633 / 23.4 | element 5, asphere |
| 11 | 15.7314 | 0.115 | air | asphere |
| 12 | 2.61844 | 2.259 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.6895 | 0.437 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.1 |  |
| 15 | infinity | 0.326 | air |  |
| 16 | infinity | 0.4 | 1.516 / 64.1 |  |
| 17 | infinity | 0.143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.12469 | -1.23554E-02 | 5.80075E-03 | -5.52763E-04 | -2.5042E-05 | 2.85396E-19 |
| 4 | -8.57159 | -2.62467E-02 | 8.44455E-02 | -7.75152E-02 | 2.24772E-02 | 2.8614E-19 |
| 6 | -20.2892 | 1.87878E-01 | -2.20824E-01 | -4.93497E-04 | -1.54041E-03 | 2.8614E-19 |
| 7 | -2.22429 | -2.86449E-01 | -1.45821E-01 | 1.78735E-01 | -1.16315E-01 | 2.8614E-19 |
| 8 | -5.94604 | -1.10168E-01 | -4.05342E-02 | -6.52604E-02 | -1.61016E-01 | 2.8614E-19 |
| 9 | -2.23499 | -2.8887E-03 | -8.47161E-02 | -1.82971E-03 | -1.44949E-02 | 2.8614E-19 |
| 10 | -2.43382 | -3.95939E-02 | -7.23182E-03 | 1.56995E-02 | 8.21342E-04 | 2.8614E-19 |
| 11 | 101.462 | 5.12353E-02 | 1.59703E-03 | -1.05066E-02 | 8.8087E-04 | 0 |
| 12 | -28.069 | 9.86456E-03 | 2.33327E-03 | 2.19647E-03 | -9.13444E-04 | 0 |
| 13 | -3.32964 | -3.63099E-02 | 1.20072E-02 | -3.63125E-03 | 8.57219E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
