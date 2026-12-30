# Miniature camera lens, 5 elements, 4.12 mm, f/2.4

- lens: US9091836B2/embodiment-2
- source: US9091836B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.4
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
5 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/2.4, with a half field of 35.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.406 | 0.65 | 1.544 / 56.1 | element 1, asphere |
| 2 | 11.651 | 0.09 | air | asphere |
| 3 | 4.624 | 0.28 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.95 | 0.37 | air | asphere |
| 5 | -6.459 | 0.33 | 1.544 / 56.1 | element 3, asphere |
| 6 | -2.625 | 0.33 | air | asphere |
| 7 | -1.22 | 0.44 | 1.635 / 24 | element 4, asphere |
| 8 | -1.419 | 0.22 | air | asphere |
| 9 | 3.379 | 0.85 | 1.544 / 56.1 | element 5, asphere |
| 10 | 1.759 | 0.21 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.1279 | 5.285E-03 | 1.1E-02 | -2.319E-02 | 1.87E-02 | 1.418E-02 | -3.576E-02 |
| 2 | 0 | -1.403E-01 | 3.172E-01 | -4.893E-01 | 4.199E-01 | -2.18E-01 | 0 |
| 3 | 0 | -2.361E-01 | 4.952E-01 | -5.972E-01 | 3.879E-01 | -1.596E-01 | 0 |
| 4 | 2.06 | -1.456E-01 | 2.874E-01 | -1.72E-01 | 7.661E-03 | 7.702E-02 | 0 |
| 5 | 0 | -1.194E-01 | 4.204E-02 | -3.706E-02 | 2.576E-01 | -1.654E-01 | -3.302E-02 |
| 6 | 0 | -3.044E-02 | 7.503E-03 | -1.392E-02 | 1.149E-01 | -3.098E-02 | -3.233E-02 |
| 7 | -5.304 | -8.453E-02 | 3.411E-02 | -1.067E-02 | 2.377E-02 | -2.645E-02 | 5.479E-03 |
| 8 | -4.342 | -7.572E-02 | 3.027E-02 | 9.316E-03 | -4.083E-03 | -2.132E-03 | 6.763E-04 |
| 9 | -17.56 | -1.537E-01 | 6.951E-02 | -1.396E-02 | 1.186E-03 | -5.457E-05 | 0 |
| 10 | -8.176 | -6.808E-02 | 1.964E-02 | -4.242E-03 | 5.018E-04 | -2.25E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.85 | mm | 0.0628 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.24 | mm | 0.0659 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.21 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated -5.56098): printed f2 -5.50, table gives -5.56.
- **Doubtful value** `f_element4` (calculated -96.9748): printed f4 -100.00 is coarse, table gives
  -96.97.
