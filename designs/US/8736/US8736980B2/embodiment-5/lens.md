# Wide-angle lens, 5 elements, 1.32 mm, f/2.2

- lens: US8736980B2/embodiment-5
- source: US8736980B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 2.2
- half_field_deg: 52.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.32 mm at f/2.2, with a half field of 52.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.154 | 0.596 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.944 | 0.29 | air | asphere |
| 3 | -1.847 | 0.373 | 1.544 / 55.9 | element 2, asphere |
| 4 | -1.304 | -0.033 | air | asphere |
| 5 | infinity | 0.11 | air | stop |
| 6 | 4.983 | 0.9 | 1.569 / 71.3 | element 3, asphere |
| 7 | -0.703 | 0.222 | air | asphere |
| 8 | -0.317 | 0.22 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.902 | 0.059 | air | asphere |
| 10 | 0.493 | 0.415 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.051 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.38E-01 | -5.6063E-02 | 1.2138E-02 | 1.0209E-02 | -7.0825E-03 | 1.4671E-03 | 0 |
| 2 | -13.626 | 5.6659E-01 | -7.3169E-01 | 9.0924E-01 | -1.2692E-01 | -6.148E-01 | 5.3475E-01 | 0 |
| 3 | -17.086 | -5.9975E-02 | -1.5849E+00 | 9.9854E+00 | -3.0384E+01 | 3.5927E+01 | 9.4103E-07 | 0 |
| 4 | -16.393 | -3.9608E-01 | 7.9771E-01 | -5.7207E+00 | 1.8297E+01 | 3.7781E+01 | 4.2387E-08 | 0 |
| 6 | 1.26 | 2.2722E-01 | -4.6291E-01 | -2.5082E+01 | 1.946E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -8.0068 | -2.1604E+00 | 7.9862E+00 | -2.3178E+01 | 3.7184E+01 | -3.1348E+01 | 1.1321E+01 | 0 |
| 8 | -3.5179 | -2.6625E+00 | 1.7754E+01 | -5.675E+01 | 9.5795E+01 | -8.1161E+01 | 2.6092E+01 | 0 |
| 9 | -0.25539 | -6.2434E-01 | 6.8902E+00 | -1.6043E+01 | 2.0753E+01 | -1.457E+01 | 4.3462E+00 | 0 |
| 10 | -6.4318 | -2.5858E-02 | -4.4515E-01 | 8.0335E-01 | -8.0619E-01 | 4.6936E-01 | -1.4224E-01 | 1.7335E-02 |
| 11 | -0.76248 | -3.1098E-01 | -2.0399E-01 | 5.889E-01 | -6.0362E-01 | 3.2544E-01 | -9.265E-02 | 1.0972E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.11 | mm | 0.161 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.56 | mm | 0.0525 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.89 | mm | 0.00712 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.35 | mm | 0.0108 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
