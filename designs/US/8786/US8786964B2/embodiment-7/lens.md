# Miniature camera lens, 3 elements, 2.06 mm, f/2.65

- lens: US8786964B2/embodiment-7
- source: US8786964B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.65
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.06 mm at f/2.65, with a half field
of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.085 | air | stop |
| 2 | 0.726 | 0.371 | 1.542 / 62.9 | element 1, asphere |
| 3 | 34.877 | 0.091 | air | asphere |
| 4 | -2.915 | 0.223 | 1.65 / 21.4 | element 2, asphere |
| 5 | 47.17 | 0.291 | air | asphere |
| 6 | -25.718 | 0.72 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.32 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3011 | -1.7816E-01 | 1.5867E+00 | -1.4491E+01 | 3.6402E+01 | -1.2268E+02 | 0 | 0 |
| 3 | 3 | -6.9718E-01 | -4.0742E+00 | 2.8152E+01 | -6.3941E+01 | -1.8618E+02 | 0 | 0 |
| 4 | 3 | -8.0776E-01 | 3.9154E+00 | -1.7817E+01 | 2.3242E+02 | -8.8822E+02 | 0 | 0 |
| 5 | -1 | -1.9274E-01 | 3.0948E+00 | 2.458E+00 | 6.5766E+01 | -1.4815E+02 | 0 | 0 |
| 6 | -1 | -1.1958E+00 | -3.6069E+00 | 2.4086E+01 | -1.0668E+02 | 1.6781E+02 | -4.7996E+02 | 6.6173E+02 |
| 7 | -12.294 | -3.4054E-01 | 6.5389E-02 | -1.3654E-01 | 8.0445E-02 | -7.9537E-02 | -4.8011E-02 | 5.0241E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
