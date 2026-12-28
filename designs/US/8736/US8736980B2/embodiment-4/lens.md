# Wide-angle lens, 5 elements, 1.34 mm, f/2.4

- lens: US8736980B2/embodiment-4
- source: US8736980B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.4
- half_field_deg: 52.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.34 mm at f/2.4, with a half field of 52.3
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
- Half field: 52.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.129 | 0.583 | 1.535 / 56.3 | element 1, asphere |
| 2 | -5.161 | 0.426 | air | asphere |
| 3 | -1.285 | 0.24 | 1.535 / 56.3 | element 2, asphere |
| 4 | -1.16 | -0.045 | air | asphere |
| 5 | infinity | 0.082 | air | stop |
| 6 | 1.488 | 1.132 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.629 | 0.127 | air | asphere |
| 8 | -0.292 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.02 | 0.067 | air | asphere |
| 10 | 0.464 | 0.408 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.042 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.3496E-01 | -3.8217E-02 | -7.5214E-04 | 1.2473E-02 | -5.8602E-03 | 1.0027E-03 | 0 |
| 2 | -17.703 | 5.3948E-01 | -3.5155E-01 | 6.471E-01 | -3.4072E-01 | -1.4404E-01 | 1.3736E+00 | 0 |
| 3 | -7.5654 | -1.9724E-01 | -2.1682E+00 | 1.0495E+01 | -3.5199E+01 | 3.5927E+01 | 9.4154E-07 | 0 |
| 4 | -5.3069 | -6.521E-01 | -8.2009E-01 | 1.1064E+01 | -4.5931E+01 | 3.7781E+01 | 3.9951E-08 | 0 |
| 6 | -0.52523 | -4.0867E-01 | 2.9207E+00 | -3.1763E+01 | 1.9828E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -9.618 | -2.7616E+00 | 9.1514E+00 | -2.347E+01 | 3.6043E+01 | -2.9177E+01 | 9.4874E+00 | 0 |
| 8 | -3.5706 | -3.3951E+00 | 1.882E+01 | -5.7231E+01 | 9.4857E+01 | -8.0072E+01 | 2.4646E+01 | 0 |
| 9 | -0.056184 | -7.2378E-01 | 6.7647E+00 | -1.5894E+01 | 2.0826E+01 | -1.4716E+01 | 4.3887E+00 | 0 |
| 10 | -5.927 | 2.3102E-02 | -4.5728E-01 | 7.88E-01 | -8.0582E-01 | 4.7192E-01 | -1.4132E-01 | 1.685E-02 |
| 11 | -0.75978 | -2.8104E-01 | -2.3021E-01 | 5.9996E-01 | -6.0721E-01 | 3.2577E-01 | -9.2094E-02 | 1.0827E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.33 | mm | 0.107 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.73 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
