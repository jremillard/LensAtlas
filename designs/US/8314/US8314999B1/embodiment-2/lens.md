# Miniature camera lens, 4 elements, 3.65 mm, f/2.65

- lens: US8314999B1/embodiment-2
- source: US8314999B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.65
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.65 mm at f/2.65, with a half field
of 29.1 degrees.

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
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.144 | air | stop |
| 2 | 1.2814 | 0.498 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.4427 | 0.054 | air | asphere |
| 4 | 13.461 | 0.471 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.97447 | 0.737 | air | asphere |
| 6 | 9.4073 | 0.568 | 1.53 / 55.8 | element 3, asphere |
| 7 | 1.69384 | 0.072 | air | asphere |
| 8 | 1.07242 | 0.566 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.48326 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.8009 | 1.88836E-01 | -1.04125E-01 | -8.60084E-02 | -1.61981E-01 | 6.21719E-01 | -9.16013E-01 | -2.07307E-01 |
| 3 | 0 | -3.50249E-01 | 2.28463E-01 | 2.15337E-02 | -2.63185E-01 | 2.90649E-02 | 5.68586E-03 | -6.19937E-01 |
| 4 | -1 | -2.99084E-01 | 3.77477E-01 | -6.0637E-02 | 2.1146E-01 | -1.06545E-01 | -9.99343E-01 | 8.38411E-01 |
| 5 | 4.68521 | 7.90977E-03 | 1.65254E-01 | 2.02882E-01 | -2.8092E-01 | -2.59201E-01 | 1.81586E+00 | -1.65088E+00 |
| 6 | -1 | 4.65319E-02 | -4.06928E-01 | 4.88437E-01 | -3.00572E-01 | 3.83779E-02 | 4.96911E-03 | 0 |
| 7 | -8.80591 | -1.12317E-01 | 6.98256E-02 | -5.18286E-02 | 1.84513E-02 | -4.07439E-03 | 4.09964E-04 | 0 |
| 8 | -0.668461 | -6.2767E-01 | 5.18664E-01 | -3.44006E-01 | 1.22913E-01 | -2.0952E-02 | 1.25752E-03 | 0 |
| 9 | -0.820325 | -3.45406E-01 | 2.1704E-01 | -1.07206E-01 | 2.9137E-02 | -4.1253E-03 | 2.62729E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.15 | mm | 0.0492 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
