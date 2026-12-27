# Miniature camera lens, 6 elements, 4.038 mm, f/2.2

- lens: US12529867B2/embodiment-1
- source: US12529867B2
- example: Embodiment 1, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.038
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Optical lens, camera
module and camera". It has 6 elements and 12 aspheric surfaces. The focal length is 4.038 mm at
f/2.2.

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
| 1 | 2.199 | 0.461 | 1.5439 / 55.951 | element 1, asphere |
| 2 | 6.078 | 0.061 | air | asphere |
| 3 | 2.858 | 0.28 | 1.6355 / 23.972 | element 2, asphere |
| 4 | 2.015 | 0.314 | air | asphere |
| 5 | 7.647 | 0.653 | 1.535 / 55.711 | element 3, asphere |
| 6 | -10.563 | 0.581 | air | asphere |
| 7 | -5.368 | 0.8 | 1.535 / 55.711 | element 4, asphere |
| 8 | -1.375 | 0.028 | air | asphere |
| 9 | 2.211 | 0.349 | 1.6613 / 20.373 | element 5, asphere |
| 10 | 1.382 | 0.76 | air | asphere |
| 11 | -2.009 | 0.355 | 1.535 / 55.711 | element 6, asphere |
| 12 | -208.051 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.212 |  |
| 14 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.00809 | 1.65E-02 | -2.96E-03 | 3.85E-02 | -1.66E-02 | -1.14E-02 | 1.8E-02 | -9.18E-04 |
| 2 | -239 | -1.68E-02 | 1.24E-01 | -4.47E-02 | -3.91E-02 | 9.73E-03 | -5.16E-03 | 2.1E-02 |
| 3 | -39.2 | -5.65E-02 | 1.14E-01 | -8.21E-02 | -1.25E-02 | -1.22E-02 | 4.09E-03 | 4.98E-04 |
| 4 | -10.8 | 1.19E-02 | 1.77E-02 | -6.31E-03 | -1.64E-02 | -4.13E-03 | 5.26E-03 | 7.5E-04 |
| 5 | 2.57 | -5.88E-02 | 3.82E-02 | -5.43E-02 | 2.43E-02 | 1.58E-02 | -1.17E-02 | 2.05E-03 |
| 6 | -30 | -3.47E-02 | -1.31E-02 | -1.13E-02 | 6.03E-03 | 5.92E-03 | -7.98E-03 | 3.07E-03 |
| 7 | -76.5 | -1.2E-02 | 3.33E-03 | 7.99E-04 | -1.99E-03 | 4.11E-05 | 4.35E-04 | -9.22E-05 |
| 8 | -4.47 | -4.72E-02 | 2.09E-02 | -7.02E-04 | 1.7E-04 | -8.37E-05 | -1.39E-05 | 2.15E-06 |
| 9 | -15.5 | -5.96E-02 | -6.67E-03 | 4.8E-03 | -7.24E-04 | -7.13E-05 | 7.62E-07 | 3.82E-06 |
| 10 | -8.04 | -6.34E-02 | 8.26E-03 | -3.27E-04 | -7.66E-05 | 6.09E-06 | 1.45E-06 | -1.34E-07 |
| 11 | -1.23 | 9.07E-03 | 1.69E-03 | -7.23E-05 | -1.18E-05 | 1.08E-07 | 1E-07 | -4.41E-09 |
| 12 | -92.8 | -1.56E-02 | 3.69E-03 | -5.08E-04 | 1.94E-05 | 5.2E-07 | -3.87E-09 | -1.75E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.038 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
