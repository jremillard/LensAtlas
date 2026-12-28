# Miniature camera lens, 5 elements, 3.85 mm, f/2.8

- lens: US8908288B2/embodiment-14
- source: US8908288B2
- example: Embodiment 14, TABLE-US-00039 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.8
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.85 mm at f/2.8, with a
half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5 | 0.35 | 1.64 / 23.3 | element 1, asphere |
| 2 | 5.409 | 0.083 | air | asphere |
| 3 | infinity | 0.062 | air | stop |
| 4 | 2.203 | 0.634 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.406 | 0.119 | air | asphere |
| 6 | -2.449 | 0.252 | 1.64 / 23.3 | element 3, asphere |
| 7 | -14.124 | 0.714 | air | asphere |
| 8 | -4.888 | 1.123 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.21 | 0.313 | air | asphere |
| 10 | -2.891 | 0.374 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.455 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.168 | -5.9186E-02 | 2.6487E-03 | -2.7681E-04 | 1.2675E-02 | -1.5878E-02 |
| 2 | -29.891 | -6.9498E-02 | 1.3492E-02 | 1.7056E-01 | -3.294E-01 | 2.3849E-01 |
| 4 | 1.897 | -7.7165E-02 | 2.7499E-02 | -5.9076E-02 | 3.4826E-02 | -9.1704E-02 |
| 5 | 3.2923 | -7.7004E-02 | 5.4069E-02 | -7.8396E-03 | -7.462E-02 | 2.6825E-02 |
| 6 | -0.49242 | -1.1676E-01 | 1.2294E-01 | 4.0035E-02 | -2.3523E-01 | 1.8391E-01 |
| 7 | 10 | -4.2679E-02 | 5.2812E-02 | -1.7178E-02 | -3.0436E-02 | 2.1638E-02 |
| 8 | 7.9045 | -6.5437E-02 | -1.6948E-02 | -1.0944E-01 | 7.124E-02 | -3.4637E-02 |
| 9 | -4.4343 | -5.7851E-02 | -2.7777E-02 | 9.7927E-03 | -8.5014E-03 | 3.6871E-03 |
| 10 | 2.0335 | -4.4555E-02 | -3.4518E-02 | 1.8748E-03 | 1.3976E-02 | -3.5292E-03 |
| 11 | -9.668 | -6.8682E-02 | 1.8431E-02 | -4.3404E-03 | 6.4416E-04 | -4.6931E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 77.53 | mm | 0.62 | printed | TABLE-US-00039 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00039 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00039 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00039 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.61 | mm | 0.0129 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
