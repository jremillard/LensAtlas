# Miniature camera lens, 6 elements, 4.7 mm, f/2.15

- lens: US9019635B2/embodiment-3
- source: US9019635B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.15
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.7 mm
at f/2.15, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.343 | air | stop |
| 2 | 1.769 | 0.736 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.606 | 0.061 | air | asphere |
| 4 | 8.797 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.262 | 0.645 | air | asphere |
| 6 | 555.177 | 0.349 | 1.64 / 23.3 | element 3, asphere |
| 7 | 48.407 | 0.265 | air | asphere |
| 8 | -1.944 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.535 | 0.04 | air | asphere |
| 10 | 8.644 | 1.024 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.904 | 0.651 | air | asphere |
| 12 | -1.884 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 6.559 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.22474 | -7.1456E-04 | 1.4915E-04 | 4.057E-03 | -1.7592E-02 | 1.9675E-02 | -8.3635E-03 |
| 3 | -1 | -4.8727E-02 | 6.7362E-02 | -1.415E-02 | -4.3551E-02 | 3.309E-02 | -1.015E-02 |
| 4 | -30 | -8.8131E-02 | 1.6421E-01 | -9.4452E-02 | 2.1681E-03 | 2.1906E-02 | -8.6166E-03 |
| 5 | -5.6111 | -2.2656E-02 | 1.089E-01 | -5.5332E-02 | 1.5002E-02 | 5.7736E-03 | 3.0257E-03 |
| 6 | -1 | -1.3685E-01 | -1.526E-03 | -1.1234E-02 | 5.6229E-03 | -1.212E-02 | 1.034E-02 |
| 7 | -1 | -9.4372E-02 | -2.7784E-02 | 1.4746E-02 | -4.215E-03 | -2.9557E-03 | 2.2471E-03 |
| 8 | -1.0871 | 1.999E-01 | -1.8853E-01 | 1.4272E-01 | -7.6562E-02 | 2.3202E-02 | -3.2216E-03 |
| 9 | -1.1198 | 1.1115E-01 | -6.633E-02 | 4.3891E-02 | -2.056E-02 | 4.865E-03 | -4.3704E-04 |
| 10 | -1 | -7.4083E-02 | 4.3367E-02 | -1.7435E-02 | 3.3556E-03 | -1.0226E-04 | -2.8032E-05 |
| 11 | -3.5141 | -3.1309E-02 | 5.767E-03 | 9.5278E-03 | -4.457E-03 | 7.6046E-04 | -4.7332E-05 |
| 12 | -3.0583 | -9.8918E-03 | 8.1718E-03 | -1.002E-03 | 9.7938E-06 | 5.7088E-06 | -2.9919E-07 |
| 13 | -6.3232 | -2.2745E-02 | 4.8494E-03 | -9.4339E-04 | 1.0738E-04 | -5.9247E-06 | 1.1659E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.22 | mm | 0.0658 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -82.91 | mm | 0.663 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.86 | mm | 0.127 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
