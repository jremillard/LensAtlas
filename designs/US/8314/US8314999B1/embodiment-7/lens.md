# Miniature camera lens, 4 elements, 3.34 mm, f/2.4

- lens: US8314999B1/embodiment-7
- source: US8314999B1
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.4
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.34 mm at f/2.4, with a half field
of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.62387 | 0.484 | 1.544 / 55.9 | element 1, asphere |
| 2 | -40.4292 | -0.031 | air | asphere |
| 3 | infinity | 0.402 | air | stop |
| 4 | -1.44497 | 0.308 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.10551 | 0.685 | air | asphere |
| 6 | 1.61368 | 0.382 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.94423 | 0.209 | air | asphere |
| 8 | 0.87552 | 0.461 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.2131 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.83027 | 1.45801E-01 | -2.77056E-01 | 2.56101E-01 | -4.62879E-01 | -2.59904E-03 | 0 |
| 2 | 5 | -1.36376E-01 | -1.84989E-01 | -1.54314E-02 | 1.16863E-01 | -4.67656E-02 | 0 |
| 4 | 2.15304 | -3.40966E-02 | 7.96106E-01 | -8.20791E-01 | 1.16252E+00 | 3.59019E-02 | 0 |
| 5 | 4.19187 | 5.09346E-02 | 3.52119E-01 | 1.62397E-02 | 1.11557E-01 | 1.38156E-02 | 0 |
| 6 | -2.49545 | -1.5171E-01 | 7.80142E-02 | -2.73728E-02 | 5.56908E-03 | -8.7419E-04 | -4.22482E-04 |
| 7 | -6.18092 | -3.82904E-02 | -1.80537E-02 | 2.03074E-02 | -1.02078E-02 | 2.27717E-03 | -2.61454E-04 |
| 8 | -1.06358 | -6.13319E-01 | 5.65257E-01 | -3.57623E-01 | 1.20384E-01 | -1.97775E-02 | 1.27456E-03 |
| 9 | -1.88715 | -3.12813E-01 | 2.42385E-01 | -1.20394E-01 | 3.05183E-02 | -3.7796E-03 | 1.97613E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.87 | mm | 0.071 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
