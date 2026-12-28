# Miniature camera lens, 3 elements, 4.39 mm, f/2.95

- lens: US8462449B2/embodiment-3
- source: US8462449B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.95
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.39 mm at f/2.95, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 1.76061 | 0.635 | 1.517 / 64.2 | element 1, asphere |
| 3 | 11.8343 | 0.711 | air | asphere |
| 4 | -0.52559 | 0.291 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.80534 | 0.05 | air | asphere |
| 6 | 3.8689 | 1.443 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.0599 | 1.1 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 |  |
| 9 | infinity | 1.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -9.14103 | 1.63739E-01 | -1.79024E-01 | 1.31365E-01 | -9.63247E-02 | 9.24424E-03 |
| 3 | 134.758 | -7.78227E-02 | -2.075E-01 | 2.02061E-01 | -1.82592E-01 | 0 |
| 4 | -1.21765 | 8.75891E-02 | -6.34442E-02 | 3.8766E-01 | -1.01609E-01 | -2.12892E-01 |
| 5 | -1.35828 | -4.93372E-02 | 3.1529E-01 | -7.49957E-02 | 3.97755E-02 | -3.76869E-02 |
| 6 | -74.5242 | -1.25879E-02 | 5.16175E-03 | -1.44615E-03 | 2.93241E-04 | -3.51199E-05 |
| 7 | -1 | -1.33268E-02 | 3.17506E-04 | 6.33543E-05 | -5.10778E-05 | 1.07695E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
