# Miniature camera lens, 6 elements, 2.91 mm, f/2.6

- lens: US8472128B2/embodiment-2
- source: US8472128B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.6
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.91 mm at f/2.6, with a
half field of 37 degrees.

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
| 1 | infinity | 0.073 | air | stop |
| 2 | -28.5714 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.18412 | 0.126 | air | asphere |
| 4 | -23.6688 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.15425 | 0.164 | air | asphere |
| 6 | 1.9929 | 0.329 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.19669 | 0.17 | air | asphere |
| 8 | -6.1989 | 0.489 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.8031 | 0.186 | air | asphere |
| 10 | -5.6577 | 0.626 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.67035 | 0.1 | air | asphere |
| 12 | 4.3311 | 0.346 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.56704 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1 | -1.99945E-01 | -2.95575E-01 | 3.63156E-01 | -1.28342E+00 | 1.84724E-02 | -9.01807E-03 |
| 3 | -2.59991 | -1.79133E-01 | -2.34962E-01 | 1.16881E-01 | 4.38306E-02 | -3.98413E-01 | -2.94656E-02 |
| 4 | -13.6411 | -3.78717E-02 | -1.57064E-01 | 3.83114E-01 | -7.35579E-01 | 8.82208E-01 | -4.0686E-01 |
| 5 | -17.7521 | -1.28666E-02 | -5.69435E-02 | 1.3659E-01 | -3.65198E-01 | 3.81649E-01 | -1.33304E-01 |
| 6 | -11.6862 | -1.10278E-01 | -3.55723E-02 | 2.53623E-01 | -3.15556E-01 | 1.22083E-01 | 0 |
| 7 | -2.80956 | -1.23346E-01 | -7.48931E-02 | 1.24393E-01 | -9.31038E-02 | 2.59415E-02 | 0 |
| 8 | 24.2955 | 7.32737E-02 | 4.3914E-02 | -2.29923E-01 | 3.04355E-01 | -1.68486E-01 | 3.62944E-02 |
| 9 | 8.91139 | -4.41321E-02 | 6.01185E-03 | 1.36926E-02 | 3.21945E-03 | -3.36698E-03 | 0 |
| 10 | -20 | -2.84601E-02 | 8.91708E-03 | -9.97159E-03 | -1.34409E-04 | 2.58371E-03 | 0 |
| 11 | -4.29397 | -8.90875E-02 | 1.44312E-01 | -1.21023E-01 | 6.64974E-02 | -1.69713E-02 | 2.63892E-03 |
| 12 | -1 | -9.2484E-02 | -3.52599E-02 | 3.07522E-02 | -6.78038E-03 | -1.56356E-03 | 7.36725E-04 |
| 13 | -4.48402 | -9.02062E-02 | 3.33096E-02 | -1.09395E-02 | 2.23692E-03 | -2.72734E-04 | 1.29863E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0018 mm, and at least 0.0183 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
