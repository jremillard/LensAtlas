# Miniature camera lens, 4 elements, 2.24 mm, f/2.51

- lens: US8988796B1/embodiment-5
- source: US8988796B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.51
- half_field_deg: 44.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.24 mm at f/2.51, with a half field of 44.2 degrees.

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
- Half field: 44.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.367 | 0.3 | 2.144 / 17.8 | element 1, asphere |
| 2 | 1.11 | 0.144 | air | asphere |
| 3 | infinity | -0.015 | air | stop |
| 4 | 3.909 | 1.483 | 1.525 / 70.3 | element 2, asphere |
| 5 | -0.932 | 0.325 | air | asphere |
| 6 | -0.341 | 0.277 | 1.639 / 23.5 | element 3, asphere |
| 7 | -0.651 | 0.03 | air | asphere |
| 8 | 0.897 | 0.606 | 1.565 / 57 | element 4, asphere |
| 9 | 3.302 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.1992 | 5.8324E-02 | -1.4402E-01 | 1.0028E+00 | -4.0021E+00 | 8.9035E+00 | -9.8479E+00 | 3.0263E+00 |
| 2 | 1.9195 | 1.2422E-01 | -5.2189E-01 | 4.2713E+00 | 1.8016E+01 | -4.2193E+02 | 2.2697E+03 | -4.1004E+03 |
| 4 | 21.734 | -9.9032E-02 | 5.9983E+00 | -1.1966E+02 | 1.4083E+03 | -9.4428E+03 | 3.3923E+04 | -5.061E+04 |
| 5 | -0.72786 | -1.2252E-01 | 5.299E-01 | -3.0301E+00 | 7.9248E+00 | -1.0795E+01 | 6.3429E+00 | -8.0066E-01 |
| 6 | -0.98774 | 2.5606E+00 | -7.974E+00 | 1.4853E+01 | -1.148E+01 | -4.474E+00 | 1.2594E+01 | -5.416E+00 |
| 7 | -3.1767 | -1.2881E-01 | -6.617E-01 | 1.1888E+00 | -4.2607E-01 | -5.172E-01 | 5.0722E-01 | -1.2485E-01 |
| 8 | -0.83817 | -4.2259E-01 | 4.3675E-01 | -4.6275E-01 | 3.138E-01 | -1.2912E-01 | 2.9275E-02 | -2.8533E-03 |
| 9 | -24.331 | 3.5717E-01 | -4.5759E-01 | 2.9937E-01 | -1.1921E-01 | 2.8364E-02 | -3.7104E-03 | 2.0238E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.68 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.72 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
