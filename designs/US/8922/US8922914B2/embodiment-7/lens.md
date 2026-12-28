# Miniature camera lens, 4 elements, 2.11 mm, f/1.95

- lens: US8922914B2/embodiment-7
- source: US8922914B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 1.95
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.11 mm at f/1.95, with a half field
of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.107 | air | stop |
| 2 | 1.268 | 0.453 | 1.544 / 55.9 | element 1, asphere |
| 3 | infinity | 0.21 | air | asphere |
| 4 | -2.812 | 0.266 | 1.642 / 22.8 | element 2, asphere |
| 5 | 3.806 | 0.092 | air | asphere |
| 6 | -6.325 | 0.678 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.534 | 0.05 | air | asphere |
| 8 | 1.649 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.496 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22941 | -2.4239E-02 | -7.7457E-02 | 1.68E-02 | -5.1007E+00 | 2.2987E+01 | -4.5849E+01 | 0 |
| 3 | -1 | -2.797E-01 | 9.9309E-02 | -6.9296E+00 | 2.7098E+01 | -6.3329E+01 | 5.604E+01 | 0 |
| 4 | -0.62569 | -8.8109E-01 | -5.9992E-01 | 7.8768E-01 | -1.1347E+01 | 2.9545E+01 | 0 | 0 |
| 5 | 1.631 | -2.4916E-01 | -5.6583E-01 | 8.18E-01 | -1.5953E+00 | 1.5946E+00 | 0 | 0 |
| 6 | 69.803 | 4.5368E-01 | -1.6824E+00 | 3.9921E+00 | -1.1285E+01 | 2.0321E+01 | -2.3196E+01 | 1.1152E+01 |
| 7 | -3.7055 | -6.0635E-01 | 9.188E-01 | -1.2318E+00 | 1.0464E+00 | 4.0605E-01 | -2.5228E+00 | 1.887E+00 |
| 8 | -0.9966 | -6.6303E-01 | 2.6643E-01 | 1.1387E+00 | -3.3199E+00 | 4.0554E+00 | -2.5446E+00 | 6.6342E-01 |
| 9 | -4.4991 | -4.0808E-01 | 5.7483E-01 | -7.6037E-01 | 6.9676E-01 | -4.19E-01 | 1.4013E-01 | -1.8869E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.48 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.05 | mm | 0.0084 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
