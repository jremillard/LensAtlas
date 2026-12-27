# Miniature camera lens, 5 elements, 3.78 mm, f/2.23

- lens: US11835792B2/embodiment-3
- source: US11835792B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.23
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.78 mm at f/2.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.344 | 0.61 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 8.979 | 0.078 | air | asphere |
| 3 | 265.187 | 0.2 | 1.67 / 19.39 | element 2, asphere |
| 4 | 5.175 | 0.278 | air | asphere |
| 5 | -4.943 | 0.353 | 1.6501 / 21.44 | element 3, asphere |
| 6 | -4.769 | 0.577 | air | asphere |
| 7 | 2.952 | 0.41 | 1.64 / 23.54 | element 4, asphere |
| 8 | 1.836 | 0.24 | air | asphere |
| 9 | 1.646 | 0.679 | 1.5444 / 55.82 | element 5, asphere |
| 10 | 1.545 | 0.25 | air | asphere |
| 11 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28272 | -4.4668E-03 | 1.0369E-01 | -8.0787E-01 | 3.5627E+00 | -1.0561E+01 | 2.0011E+01 | -2.3562E+01 |
| 2 | -40.297 | -1.1662E-01 | 1.1331E-01 | -2.2734E-01 | 9.0441E-01 | -3.3921E+00 | 7.2635E+00 | -8.3589E+00 |
| 3 | -99.5 | -5.8624E-02 | 2.8195E-01 | 5.7555E-01 | -5.2427E+00 | 2.0652E+01 | -4.9575E+01 | 7.4383E+01 |
| 4 | -64.593 | 6.5333E-02 | 5.0889E-01 | -3.2858E+00 | 2.2855E+01 | -1.0337E+02 | 2.9389E+02 | -5.0532E+02 |
| 5 | -15.717 | -2.3136E-01 | -9.7063E-02 | 1.7822E+00 | -1.3457E+01 | 5.678E+01 | -1.4337E+02 | 2.1497E+02 |
| 6 | -14.436 | -2.0574E-01 | 1.6269E-01 | -6.2519E-01 | 2.7542E+00 | -8.3322E+00 | 1.6481E+01 | -1.9704E+01 |
| 7 | -44.841 | -2.1966E-02 | -3.4358E-02 | -1.2859E-02 | -6.6889E-02 | 1.5175E-01 | -1.4219E-01 | 7.0368E-02 |
| 8 | -23.683 | -1.1673E-01 | 2.0535E-01 | -2.9362E-01 | 2.4187E-01 | -1.2763E-01 | 4.4083E-02 | -9.5724E-03 |
| 9 | -11.85 | -3.1783E-01 | 2.1409E-01 | -9.2895E-02 | 3.054E-02 | -7.3068E-03 | 1.1835E-03 | -1.202E-04 |
| 10 | -2.7676 | -2.6235E-01 | 1.8915E-01 | -1.0818E-01 | 4.3249E-02 | -1.1332E-02 | 1.8738E-03 | -1.8616E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5549E+01 | -4.3879E+00 |
| 2 | 4.4805E+00 | -7.1932E-01 |
| 3 | -6.3403E+01 | 2.3223E+01 |
| 4 | 4.827E+02 | -1.9663E+02 |
| 5 | -1.7459E+02 | 5.8726E+01 |
| 6 | 1.3055E+01 | -3.673E+00 |
| 7 | -1.7429E-02 | 1.6805E-03 |
| 8 | 1.1792E-03 | -6.2705E-05 |
| 9 | 6.8037E-06 | -1.621E-07 |
| 10 | 1.0059E-05 | -2.2567E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
