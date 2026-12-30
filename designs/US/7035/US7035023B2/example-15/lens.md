# Miniature camera lens, 3 elements, 3.7 mm, f/2.8

- lens: US7035023B2/example-15
- source: US7035023B2
- example: Example 15, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.7 mm at f/2.8, with a half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.33 | air | stop |
| 2 | 2.415 | 1.5 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -1.231 | 0.18 | air | asphere |
| 4 | -0.739 | 0.8 | 1.81474 / 37 | element 2, asphere |
| 5 | -13.424 | 0.15 | air | asphere |
| 6 | 1.251 | 1.1 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 6.116 | 1.88 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -16.1821 | 1.26339E-01 | -1.49453E-01 | 1.21928E-01 | -7.59444E-02 |
| 3 | -6.29733 | -1.70865E-01 | 6.69123E-02 | -3.54099E-02 | 6.45041E-03 |
| 4 | -3.46803 | -1.75461E-01 | 1.75124E-01 | -1.03858E-01 | 3.37914E-02 |
| 5 | 87.1851 | -9.94954E-02 | 1.1173E-01 | -5.14524E-02 | 1.29992E-02 |
| 6 | -5.81742 | 4.06992E-03 | -9.85788E-03 | -2.20726E-03 | 7.06212E-04 |
| 7 | -12.8505 | 5.20884E-02 | -4.00771E-02 | 8.9736E-03 | -8.09832E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
