# Wide-angle lens, 6 elements, 2.04 mm, f/2.24

- lens: US10564394B2/example-6
- source: US10564394B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.04
- f_number: 2.24
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.04 mm at f/2.24, with a half field of 59.8 degrees.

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
- Half field: 59.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.355 | 1.5348 / 55.66 | element 1, asphere |
| 2 | 2.265 | 0.838 | air | asphere |
| 3 | infinity | -0.072 | air | stop |
| 4 | 1.514 | 0.55 | 1.5443 / 55.86 | element 2, asphere |
| 5 | -5.955 | 0.125 | air | asphere |
| 6 | 6.172 | 0.22 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 2.867 | 0.11 | air | asphere |
| 8 | 36.388 | 0.641 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -0.789 | 0.035 | air | asphere |
| 10 | -3.81 | 0.365 | 1.6391 / 23.25 | element 5, asphere |
| 11 | 7.308 | 0.3 | air | asphere |
| 12 | 2.298 | 0.38 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.865 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.69505E-01 | -9.80824E-02 | 3.97059E-02 | -1.19501E-02 | 1.62839E-03 | 0 | 0 |
| 2 | 0 | 3.20721E-01 | -1.07595E-01 | 1.87662E-01 | -1.17522E-01 | 0 | 0 | 0 |
| 4 | 0 | 2.47869E-02 | -2.99024E-01 | 9.4477E-01 | -2.71258E+00 | 0 | 0 | 0 |
| 5 | 0 | -3.56643E-01 | 1.65878E-01 | -9.33836E-01 | -2.63833E-01 | 0 | 0 | 0 |
| 6 | 0 | -6.46652E-01 | -4.28751E-01 | 2.44503E+00 | -8.97831E+00 | 1.0542E+01 | 0 | 0 |
| 7 | 0 | -4.24558E-01 | 5.58791E-01 | -1.05792E+00 | 7.07424E-01 | 1.967E-01 | 0 | 0 |
| 8 | 0 | -2.76251E-01 | 1.7002E+00 | -4.30599E+00 | 5.68225E+00 | -4.10168E+00 | 1.20191E+00 | 0 |
| 9 | -3.56367 | -2.76503E-01 | 7.14179E-01 | -6.05258E-01 | -1.95804E+00 | 5.71799E+00 | -5.45873E+00 | 1.87436E+00 |
| 10 | 0 | 4.27935E-01 | -5.59142E-01 | -5.10738E-02 | 2.80629E-01 | -1.2026E-01 | 2.84071E-02 | -4.72685E-03 |
| 11 | 0 | 3.04032E-01 | -5.39856E-01 | 3.46777E-01 | -8.74799E-02 | -6.69764E-03 | 7.97562E-03 | -1.23734E-03 |
| 12 | 0 | -2.77926E-01 | 6.51094E-02 | -1.17695E-02 | 4.26886E-02 | -3.11569E-02 | 8.59027E-03 | -8.51266E-04 |
| 13 | -4.51473 | -1.69988E-01 | 8.97879E-02 | -4.67236E-02 | 1.6117E-02 | -2.89685E-03 | 1.84517E-04 | 5.3029E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.04 | mm | 0.00816 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.8 deg | 2.28 | mm | 0.0456 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
