# Camera lens, 5 elements, 12.01 mm, f/2.69

- lens: US10288845B2/embodiment-12
- source: US10288845B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.01
- f_number: 2.69
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.01 mm at f/2.69, with a half field of 12.4 degrees.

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
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.03 | 2.605 | 1.545 / 56 | element 1, asphere |
| 2 | 19.365 | 0.109 | air | asphere |
| 3 | infinity | 0.423 | air | stop |
| 4 | -9.028 | 0.35 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.128 | 0.055 | air | asphere |
| 6 | 2.367 | 0.695 | 1.544 / 56 | element 3, asphere |
| 7 | 3.711 | 0.64 | air | asphere |
| 8 | 10.648 | 0.35 | 1.544 / 56 | element 4, asphere |
| 9 | 4.058 | 0.055 | air | asphere |
| 10 | 3.415 | 0.57 | 1.66 / 20.4 | element 5, asphere |
| 11 | 11.771 | 0.5 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.089 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.04995 | -2.1814E-03 | 1.5059E-03 | -1.0183E-03 | 3.5772E-04 | -7.1581E-05 | 7.4335E-06 | -3.2276E-07 |
| 2 | -78.34 | 1.0433E-02 | -9.6042E-03 | 7.3861E-03 | -3.2606E-03 | 5.8648E-04 | -4.43E-06 | -6.8985E-06 |
| 4 | -24.11 | 1.1185E-01 | -1.8461E-01 | 1.9878E-01 | -1.3187E-01 | 5.0356E-02 | -1.0117E-02 | 8.2823E-04 |
| 5 | 3.4274 | 2.3544E-01 | -4.8788E-01 | 4.0983E-01 | -3.4629E-02 | -1.7027E-01 | 1.0308E-01 | -1.8752E-02 |
| 6 | 1.2797 | 1.0866E-01 | -2.8762E-01 | 1.2848E-01 | 2.1795E-01 | -2.9585E-01 | 1.3476E-01 | -2.1849E-02 |
| 7 | 5.0535 | -5.2529E-02 | 1.0339E-01 | -2.5957E-01 | 3.6489E-01 | -2.7572E-01 | 1.0898E-01 | -1.7686E-02 |
| 8 | 26.949 | 3.9894E-03 | -2.8544E-02 | 2.4999E-02 | -1.0139E-02 | -2.7687E-03 | 4.4349E-03 | -1.0912E-03 |
| 9 | -99 | 1.96E-01 | -4.2936E-01 | 5.6055E-01 | -3.9955E-01 | 1.4493E-01 | -2.23E-02 | 5.8897E-04 |
| 10 | -10.408 | 3.7393E-02 | -1.4159E-01 | 1.8405E-01 | -9.1397E-02 | 1.6231E-03 | 1.1822E-02 | -2.5916E-03 |
| 11 | 12.689 | -2.2869E-02 | 2.0879E-03 | -1.5495E-02 | 2.9991E-02 | -2.2304E-02 | 7.4559E-03 | -9.3914E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.01 | mm | 0.048 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.17 | mm | 0.0814 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.28 | mm | 0.0982 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.1 | mm | 0.0568 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
