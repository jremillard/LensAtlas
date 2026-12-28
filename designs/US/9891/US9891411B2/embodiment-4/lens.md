# Wide-angle lens, 5 elements, 3.608 mm, f/1.9

- lens: US9891411B2/embodiment-4
- source: US9891411B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.608
- f_number: 1.9
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.608 mm at
f/1.9, with a half field of 47.5 degrees.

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
- Half field: 47.5001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.203982664 | 0.509 | 1.515 / 56.55 | element 1, asphere |
| 3 | 8.545115132 | 0 | air | asphere |
| 4 | infinity | 0.233 | air |  |
| 5 | 8.57314225 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 6 | 3.009442429 | 0.126 | air | asphere |
| 7 | 4.383515797 | 0.361 | 1.545 / 55.96 | element 3, asphere |
| 8 | -48.04160928 | 0.592 | air | asphere |
| 9 | -2.618667281 | 0.585 | 1.545 / 55.96 | element 4, asphere |
| 10 | -0.894589412 | 0.1 | air | asphere |
| 11 | 2.895720542 | 0.5 | 1.545 / 55.96 | element 5, asphere |
| 12 | 0.849900761 | 0.699 | air | asphere |
| 13 | infinity | 0.42 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.675 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.49384 | 6.903448E-02 | 1.430597E-01 | -7.421515E-01 | 1.485228E+00 | -1.690058E+00 | 1.024396E+00 | -2.652454E-01 |
| 3 | 52.33785 | -1.122808E-01 | 2.172585E-01 | -7.597869E-01 | 1.218324E+00 | -1.165078E+00 | 6.104922E-01 | -1.389226E-01 |
| 5 | -89.9981 | -1.910695E-01 | 2.811059E-01 | -7.45379E-01 | 1.041116E+00 | -7.901661E-01 | 3.099708E-01 | -4.802267E-02 |
| 6 | -41.65744 | -1.360327E-01 | 4.753562E-01 | -1.121127E+00 | 1.447988E+00 | -1.044129E+00 | 3.886715E-01 | -5.866395E-02 |
| 7 | -13.859 | -2.347956E-01 | 5.749019E-01 | -9.132281E-01 | 8.817972E-01 | -5.312952E-01 | 1.909436E-01 | -3.059698E-02 |
| 8 | -90 | -1.613054E-01 | 2.668655E-01 | -4.701049E-01 | 6.118393E-01 | -5.232349E-01 | 2.499582E-01 | -4.726179E-02 |
| 9 | 1.157384 | -1.361271E-01 | 1.69169E-01 | -2.164328E-01 | 2.301093E-01 | -1.466223E-01 | 5.338842E-02 | -8.541943E-03 |
| 10 | -2.076788 | -7.934995E-03 | -6.552293E-02 | 8.58822E-02 | -8.650795E-02 | 6.485533E-02 | -2.301498E-02 | 2.937819E-03 |
| 11 | -89.94598 | 4.7069E-02 | -5.96974E-02 | 2.808755E-02 | -8.16448E-03 | 1.404226E-03 | -1.274012E-04 | 4.68812E-06 |
| 12 | -5.370065 | -2.437888E-02 | 1.952056E-03 | 9.449447E-05 | -1.082569E-04 | 1.551474E-05 | -7.406281E-07 | -9.228775E-10 |

| surface | A18 |
|---|---|
| 2 | 5.170213E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6076 | mm | 0.0144 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.263 | mm | 0.0581 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.371 | mm | 0.059 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.221 | mm | 0.0178 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  refractive indices, Abbe numbers, conic constants.
- **Doubtful value** `f_element2` (calculated -7.32613): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
