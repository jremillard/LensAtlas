# Miniature camera lens, 6 elements, 3.36 mm, f/2.4

- lens: US8643957B2/embodiment-4
- source: US8643957B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2.4
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.36 mm at f/2.4, with a half field of 39.5
degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.104 | air | stop |
| 2 | 1.933 | 0.426 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.287 | 0.1 | air | asphere |
| 4 | 3.602 | 0.234 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.278 | 0.162 | air | asphere |
| 6 | 2.206 | 0.391 | 1.544 / 55.9 | element 3, asphere |
| 7 | 31.367 | 0.414 | air | asphere |
| 8 | -0.872 | 0.232 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.375 | 0.05 | air | asphere |
| 10 | 10.91 | 0.687 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.884 | 0.191 | air | asphere |
| 12 | 4.6 | 0.276 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.757 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.9921 | 5.2627E-03 | 3.2472E-01 | -1.3632E+00 | 1.3266E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | -8.2573 | -8.1698E-02 | -1.5394E-01 | 3.9719E-01 | -1.2773E+00 | 6.6948E-01 | -3.4242E-01 |
| 4 | -19.116 | -2.1639E-01 | 4.717E-01 | -1.2244E+00 | 1.1559E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -5.7747 | -2.6578E-01 | 3.8804E-01 | -3.1728E-01 | 8.4893E-02 | -2.7697E-01 | 1.1117E-01 |
| 6 | -2.6741 | -1.6983E-01 | -4.8016E-02 | 1.1718E-01 | -1.2437E-01 | -1.1046E-01 | 1.2588E-01 |
| 7 | -1 | -1.2392E-02 | -1.8238E-01 | 3.8981E-02 | 8.0491E-03 | 2.9757E-02 | 2.1626E-03 |
| 8 | -1.5955 | 3.6797E-01 | -8.6085E-01 | 1.1386E+00 | -9.2466E-01 | 5.9783E-01 | -2.0243E-01 |
| 9 | -2.4668 | 1.2521E-01 | -2.7396E-01 | 3.3339E-01 | -2.4179E-01 | 1.2969E-01 | -3.2535E-02 |
| 10 | -30 | -1.4944E-01 | 1.7878E-01 | -9.5473E-02 | 1.4553E-02 | 1.1462E-03 | -4.5306E-04 |
| 11 | -5.2769 | -5.8222E-02 | 1.9466E-03 | 1.0837E-01 | -8.5163E-02 | 2.5813E-02 | -2.9818E-03 |
| 12 | -10.907 | -1.2983E-01 | 3.5852E-02 | -5.9786E-03 | 5.3077E-04 | 1.8975E-04 | -4.8984E-05 |
| 13 | -5.336 | -8.593E-02 | 2.5299E-02 | -6.3028E-03 | 1.0548E-03 | -1.3106E-04 | 8.7158E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
