# Miniature camera lens, 6 elements, 4.28 mm

- lens: US9046672B2/embodiment-10
- source: US9046672B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 7.298 | 0.3 | 1.611 / 27.6 | element 1, asphere |
| 3 | 8.599 | 0.05 | air | asphere |
| 4 | 3.054 | 0.762 | 1.544 / 56.1 | element 2, asphere |
| 5 | -2.459 | 0.293 | air | asphere |
| 6 | -2.119 | 0.3 | 1.63 / 23.5 | element 3, asphere |
| 7 | -17.09 | 0.381 | air | asphere |
| 8 | -17.285 | 0.303 | 1.64 / 23.3 | element 4, asphere |
| 9 | -17.793 | 0.284 | air | asphere |
| 10 | 7.126 | 0.915 | 1.547 / 53.1 | element 5, asphere |
| 11 | -1.786 | 0.412 | air | asphere |
| 12 | -1.78 | 0.3 | 1.512 / 57.9 | element 6, asphere |
| 13 | 2.904 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.42E-02 | -6.47E-03 | 8.94E-03 | -1.12E-02 |
| 3 | 0 | -3.74E-02 | 2.81E-02 | -1.38E-02 | 7.56E-03 |
| 4 | 0 | -2.35E-03 | 1.23E-02 | -2.44E-02 | -3.17E-03 |
| 5 | 0 | -4.76E-02 | -1.67E-02 | 1.11E-02 | -1.01E-02 |
| 6 | 0 | -5.17E-02 | 1.07E-02 | 4.24E-03 | 1.24E-02 |
| 7 | 0 | -2.77E-02 | -6.49E-03 | -1.15E-02 | 6.18E-03 |
| 8 | 0 | -2.01E-02 | -5.16E-03 | 8.27E-03 | -9.12E-03 |
| 9 | 0 | -7.88E-02 | 4.09E-02 | -4.6E-03 | 9.17E-04 |
| 10 | 0 | -9.75E-02 | 3.07E-02 | -1.93E-02 | 3.23E-03 |
| 11 | 0 | 8.85E-02 | -3.33E-02 | 8.16E-03 | -1.78E-03 |
| 12 | 0 | 5.7E-02 | -6.04E-02 | 3.17E-02 | -6.38E-03 |
| 13 | 0 | -9.34E-02 | 1.78E-02 | -2.38E-03 | 8.48E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
