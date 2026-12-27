# Miniature camera lens, 6 elements, 4.057 mm, f/2.2

- lens: US12529867B2/table-1
- source: US12529867B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.057
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Optical lens, camera
module and camera". It has 6 elements and 12 aspheric surfaces. The focal length is 4.057 mm at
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
| 1 | 1.817 | 0.533 | 1.5439 / 55.951 | element 1, asphere |
| 2 | 4.875 | 0.057 | air | asphere |
| 3 | 3.131 | 0.226 | 1.6355 / 23.972 | element 2, asphere |
| 4 | 2.338 | 0.277 | air | asphere |
| 5 | 5.096 | 0.377 | 1.535 / 55.711 | element 3, asphere |
| 6 | -10.005 | 0.285 | air | asphere |
| 7 | -1.925 | 0.901 | 1.535 / 55.711 | element 4, asphere |
| 8 | -1.397 | 0.028 | air | asphere |
| 9 | 17.137 | 0.965 | 1.6613 / 20.373 | element 5, asphere |
| 10 | 4.87 | 0.467 | air | asphere |
| 11 | -3.903 | 0.412 | 1.535 / 55.711 | element 6, asphere |
| 12 | 8.459 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.212 |  |
| 14 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25 | 1.01E-02 | -6.23E-03 | 1.51E-02 | -1.78E-02 | -1.05E-03 | 1.92E-02 | -1.94E-02 |
| 2 | -190 | -4.33E-02 | 7.97E-02 | -1.63E-02 | -5.99E-02 | -2.77E-02 | 1.25E-02 | 1.03E-02 |
| 3 | -65.1 | -8.39E-02 | 1.77E-01 | -7.21E-02 | -4.02E-02 | -3.37E-02 | -7.16E-03 | 3.41E-02 |
| 4 | -23.8 | 5.72E-02 | 7.33E-03 | 2.42E-02 | 1.91E-03 | -3.17E-02 | -2.63E-02 | 3.3E-02 |
| 5 | 20.4 | -8.21E-02 | -3.41E-03 | -6.97E-02 | 1.58E-02 | 3.38E-03 | -1.08E-02 | 8.73E-03 |
| 6 | -122 | -1.51E-02 | -1.14E-02 | -2.02E-02 | -2.48E-04 | 6.04E-03 | -5.54E-03 | 6.17E-03 |
| 7 | -4.36 | 4.75E-04 | 3.35E-02 | 1.56E-03 | -2.62E-03 | -8.2E-05 | 4.13E-04 | -1.93E-04 |
| 8 | -3.61 | -6.35E-02 | 2.71E-02 | 1.28E-03 | 3.01E-04 | -3.65E-05 | -1.25E-05 | -2.11E-05 |
| 9 | 99.5 | -4.89E-02 | -8.18E-03 | 1.8E-03 | -2.12E-04 | -2.25E-04 | -2.86E-05 | 1.06E-05 |
| 10 | -43.8 | -1.8E-02 | -3.56E-04 | 1.21E-04 | 5.41E-06 | -1.06E-06 | -8.17E-08 | 1.01E-08 |
| 11 | -1.34 | -2.44E-03 | 5.79E-04 | 4.6E-05 | 1.92E-07 | -3.1E-07 | -2.43E-08 | 2.56E-09 |
| 12 | -15.2 | -2.56E-02 | 3.14E-03 | -3.37E-04 | 1.95E-05 | -3.35E-07 | -4.89E-08 | 4.57E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.057 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
