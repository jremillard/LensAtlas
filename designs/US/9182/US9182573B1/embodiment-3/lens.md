# Wide-angle lens, 5 elements, 2.68 mm, f/1.9

- lens: US9182573B1/embodiment-3
- source: US9182573B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 1.9
- half_field_deg: 47.26
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.68 mm at f/1.9, with a half field of 47.26 degrees.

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
- Half field: 47.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.318 | 0.34 | 1.533 / 55.7 | element 1, stop, asphere |
| 2 | 3.78 | 0.1 | air | asphere |
| 3 | 1.742 | 0.25 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.966 | 0.19 | air | asphere |
| 5 | 19.186 | 0.79 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.491 | 0.26 | air | asphere |
| 7 | -0.464 | 0.28 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.831 | 0.03 | air | asphere |
| 9 | 0.892 | 0.86 | 1.533 / 55.7 | element 5, asphere |
| 10 | 1.386 | 0.48 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.939 | 1.8721E-02 | 8.7992E-02 | -3.5098E-01 | 3.9236E-01 | -2.0339E-02 | -3.6738E-01 | 0 |
| 2 | -10 | -2.5731E-01 | 2.184E-01 | -2.3439E-01 | 5.5266E-02 | -3.0704E-01 | 1.2978E-01 | -6.8278E-02 |
| 3 | -2.6466 | -3.4137E-01 | 8.7612E-02 | -1.6378E-01 | -5.2693E-01 | 1.6607E+00 | -1.8884E+00 | 0 |
| 4 | 1.2263 | -1.7168E-01 | -1.9879E-01 | 1.2509E-01 | 6.848E-02 | -2.4772E-01 | 9.2492E-02 | 0 |
| 5 | 50 | -4.6447E-02 | -1.5991E-02 | -5.9608E-02 | -3.7098E-02 | 9.6679E-02 | -2.7665E-02 | 0 |
| 6 | -0.85676 | -8.7186E-02 | -7.6778E-02 | -8.827E-02 | 2.8992E-01 | -2.8928E-01 | 1.0833E-01 | 0 |
| 7 | -2.9771 | -2.8436E-01 | 1.3488E-01 | 3.7199E-02 | 2.8377E-02 | -1.0948E-01 | 5.1962E-02 | 0 |
| 8 | -4.1256 | -1.8269E-01 | 1.1976E-01 | 3.2539E-02 | -4.3114E-02 | 2.5969E-03 | 4.4518E-03 | 0 |
| 9 | -5.6506 | -2.1514E-02 | -2.3952E-02 | -6.0763E-03 | 9.4797E-03 | -3.2144E-03 | 3.6789E-04 | 0 |
| 10 | -3.1528 | -1.3639E-02 | -2.1954E-02 | 1.1151E-02 | -2.7039E-03 | 3.2351E-04 | -1.6051E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.397 | mm | 0.0832 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.065 | mm | 0.161 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.629 | mm | 0.021 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.311 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.924 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
