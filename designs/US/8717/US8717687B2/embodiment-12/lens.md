# Miniature camera lens, 5 elements, 3.65 mm, f/2.08

- lens: US8717687B2/embodiment-12
- source: US8717687B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.08
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 3.65 mm at f/2.08, with a half field of
37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop |
| 2 | 1.74436 | 0.488 | 1.544 / 55.9 | element 1, asphere |
| 3 | 100 | 0.088 | air | asphere |
| 4 | infinity | 0.028 | air |  |
| 5 | 6.4634 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 6 | 2.05259 | 0.377 | air | asphere |
| 7 | 4.3745 | 0.507 | 1.544 / 55.9 | element 3, asphere |
| 8 | 14.9033 | 0.509 | air | asphere |
| 9 | -16.4609 | 0.697 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.76302 | 0.124 | air | asphere |
| 11 | -3.2917 | 0.32 | 1.535 / 56.3 | element 5, asphere |
| 12 | 0.86748 | 0.7 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.750319 | -2.47056E-02 | 1.30719E-02 | -8.92744E-02 | 9.63043E-02 | -4.15706E-02 | -3.52843E-02 |
| 3 | -1 | -3.83499E-02 | 9.28313E-02 | -1.04061E-01 | -1.52804E-01 | 3.03426E-01 | -1.76062E-01 |
| 5 | 0.0928883 | -1.41993E-01 | 3.53848E-01 | -4.53164E-01 | 1.31614E-01 | 1.84925E-01 | -1.21399E-01 |
| 6 | 1.07443 | -1.52433E-01 | 2.99523E-01 | -2.9697E-01 | 6.19993E-02 | 1.2015E-01 | -6.53581E-02 |
| 7 | -88.0846 | -3.16043E-03 | -9.23904E-02 | 4.68151E-02 | 5.1977E-02 | -9.3479E-02 | 3.59738E-02 |
| 8 | -1 | -1.19025E-01 | 8.43335E-02 | -1.8044E-01 | 1.55508E-01 | -7.19459E-02 | 1.24961E-02 |
| 9 | -1 | -9.514E-02 | 1.36125E-01 | -1.43875E-01 | 7.6064E-02 | -2.66438E-02 | 4.01959E-03 |
| 10 | -4.32106 | -8.62573E-02 | 8.12196E-02 | -3.23427E-02 | 7.90923E-03 | -1.04248E-03 | 5.57297E-05 |
| 11 | -62.3005 | -1.04548E-01 | 4.04467E-03 | 1.80733E-02 | -5.81051E-03 | 7.04785E-04 | -2.99369E-05 |
| 12 | -7.1253 | -9.17438E-02 | 3.38576E-02 | -9.47795E-03 | 1.56106E-03 | -1.40695E-04 | 5.16127E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.26 | mm | 0.0261 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.19 | mm | 0.0895 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.25 | mm | 0.01 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
