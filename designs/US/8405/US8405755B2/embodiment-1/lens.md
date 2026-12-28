# Miniature camera lens, 4 elements, 3.3 mm, f/2.85

- lens: US8405755B2/embodiment-1
- source: US8405755B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.85
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.3 mm at f/2.85, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 1.50811 | 0.542 | 1.53 / 55.8 | element 1, asphere |
| 3 | 56.8702 | 0.613 | air | asphere |
| 4 | -0.88083 | 0.307 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.75896 | 0.13 | air | asphere |
| 6 | 3.9364 | 0.703 | 1.53 / 55.8 | element 3, asphere |
| 7 | -3.2791 | 0.11 | air | asphere |
| 8 | 0.95153 | 0.359 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.71543 | 0.505 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.5 | 1.517 / 64.2 |  |
| 13 | infinity | 0.099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.598526 | -3.52858E-03 | -1.10709E-01 | 9.52361E-01 | -4.29922E+00 | 5.27862E+00 | 5.84685E+00 | -1.30278E+01 |
| 3 | 0 | -9.96427E-02 | 2.21584E-02 | -4.72746E-01 | 5.96972E-01 | -1.30003E+00 | 3.11793E+00 | -3.16889E+00 |
| 4 | -5.21932 | -8.33369E-01 | 2.1169E+00 | -3.7577E+00 | 5.26853E+00 | -6.07557E+00 | 5.19865E+00 | -2.45794E+00 |
| 5 | 0 | -1.81192E-01 | 8.8544E-01 | -1.41316E+00 | 1.82793E+00 | -1.45351E+00 | 6.31486E-01 | -1.15681E-01 |
| 6 | 5.21668 | -6.77805E-02 | 1.32369E-01 | -1.4915E-01 | 6.29759E-02 | 2.49131E-03 | -9.73877E-03 | 2.03662E-03 |
| 7 | 0 | 4.81749E-02 | 4.51541E-02 | -4.60215E-02 | 9.64991E-03 | 2.44594E-03 | -6.82981E-04 | -5.86335E-05 |
| 8 | -3.8022 | -2.25623E-01 | 1.25777E-01 | -5.78495E-02 | 1.84474E-02 | -2.78081E-03 | 1.40854E-04 | -1.37212E-06 |
| 9 | -2.99628 | -1.67256E-01 | 7.70112E-02 | -2.47152E-02 | 3.04145E-03 | 6.53407E-04 | -2.44938E-04 | 2.43698E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.23 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.5 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
