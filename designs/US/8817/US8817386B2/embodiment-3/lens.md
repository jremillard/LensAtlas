# Miniature camera lens, 4 elements, 3.78 mm, f/2.88

- lens: US8817386B2/embodiment-3
- source: US8817386B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.88
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.78 mm at f/2.88, with a half field
of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.17915 | 0.516 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.1272 | 0.002 | air | asphere |
| 3 | infinity | 0.048 | air | stop |
| 4 | -4.5412 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.3865 | 0.535 | air | asphere |
| 6 | -1.05064 | 0.506 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.929 | 0.714 | air | asphere |
| 8 | -8.6323 | 0.338 | 1.535 / 56.3 | element 4, asphere |
| 9 | 3.0953 | 0.4 | air | asphere |
| 10 | infinity | 0.6 | 1.516 / 64.1 |  |
| 11 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.55929 | 3.14938E-01 | -2.23212E-01 | -8.39163E-02 | 5.34268E-01 | -9.85804E-01 | 1.87632E-01 |
| 2 | -9.81109 | 9.81846E-02 | 1.22059E-02 | -1.22161E+00 | 3.06922E+00 | -4.49957E+00 | 2.87282E+00 |
| 4 | 0 | 3.97738E-01 | -2.64111E-01 | -1.89548E-01 | 2.45211E-02 | 3.23607E+00 | -4.36902E+00 |
| 5 | -0.350582 | 3.88578E-01 | -2.10808E-01 | 6.34909E-01 | -9.84493E-01 | 2.35679E+00 | -9.26722E-01 |
| 6 | -0.298741 | -1.70023E-01 | -2.45176E-01 | 9.28091E-01 | -2.05715E+00 | 2.7673E+00 | -2.23239E+00 |
| 7 | -0.792197 | -4.10808E-02 | 5.25558E-02 | -3.38048E-01 | 6.19035E-01 | -2.02998E-01 | -6.99863E-02 |
| 8 | -2.65213 | -1.05587E-01 | 3.47181E-02 | 8.59769E-03 | -6.15059E-03 | 1.15765E-03 | -7.64029E-05 |
| 9 | -3.53009 | -1.6411E-01 | 7.45637E-02 | -2.84471E-02 | 6.9484E-03 | -8.46902E-04 | 3.81769E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
