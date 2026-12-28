# Miniature camera lens, 5 elements, 2.34 mm, f/2.05

- lens: US8736984B1/embodiment-8
- source: US8736984B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: 2.05
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.34 mm at f/2.05, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 1.105 | 0.465 | 1.535 / 55.7 | element 1, asphere |
| 3 | 4.62 | 0.144 | air | asphere |
| 4 | 3.359 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.721 | 0.187 | air | asphere |
| 6 | -4.767 | 0.354 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.623 | 0.036 | air | asphere |
| 8 | -0.543 | 0.24 | 1.633 / 23.4 | element 4, asphere |
| 9 | -0.748 | 0.065 | air | asphere |
| 10 | 1.085 | 0.323 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.551 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0017076 | -3.77E-02 | 2.4933E-01 | -2.3236E+00 | 7.4966E+00 | -1.2234E+01 | 1.3104E+00 | 0 |
| 3 | 45.998 | -4.4241E-01 | -2.5256E-01 | -7.677E-01 | -2.1088E+00 | 6.0719E+00 | -8.103E+00 | 0 |
| 4 | 23.444 | -8.9446E-01 | -8.9991E-01 | 1.5785E+00 | -7.2831E+00 | 1.4097E+01 | -2.0458E+00 | 0 |
| 5 | -16.738 | -9.2469E-02 | -8.0607E-01 | -6.7346E-01 | 1.2084E+01 | -3.4497E+01 | 2.9011E+01 | 0 |
| 6 | 10.598 | -1.7665E-01 | -1.136E+00 | 6.5997E+00 | -6.3532E+00 | -1.6981E+01 | 4.2728E+01 | -3.9318E+01 |
| 7 | -3.0871 | 1.542E-01 | -8.8788E-01 | 3.142E+00 | -4.498E+00 | 6.2522E+00 | -3.6792E+00 | 0 |
| 8 | -4.4191 | 7.6186E-01 | -1.0433E+00 | 4.1134E+00 | -1.7877E+01 | 3.7745E+01 | -3.9524E+01 | 1.6446E+01 |
| 9 | -6.8985 | -1.9162E-01 | 1.9467E+00 | -5.278E+00 | 8.8275E+00 | -8.3709E+00 | 3.7281E+00 | -5.3551E-01 |
| 10 | -5.0609 | -1.5389E+00 | 3.902E+00 | -7.8833E+00 | 1.098E+01 | -8.9532E+00 | 3.848E+00 | -6.784E-01 |
| 11 | -4.5964 | -6.7458E-01 | 1.2759E+00 | -1.982E+00 | 2.0565E+00 | -1.3293E+00 | 4.7884E-01 | -7.2562E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.72 | mm | 0.0458 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
