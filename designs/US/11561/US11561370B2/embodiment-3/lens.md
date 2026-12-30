# Miniature camera lens, 4 elements, 2.24 mm, f/2.05

- lens: US11561370B2/embodiment-3
- source: US11561370B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.05
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens device". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.24 mm at f/2.05, with a half field of
38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.146370443 | air | stop |
| 2 | 1.04389493888 | 0.418022841 | 1.5445 / 55.99 | element 1, asphere |
| 3 | 4.10074677056 | 0.23534438 | air | asphere |
| 4 | -2.95151209224 | 0.277674914 | 1.6613 / 20.373 | element 2, asphere |
| 5 | -26.1365401952 | 0.190497209 | air | asphere |
| 6 | -3.00680503161 | 0.445410079 | 1.5445 / 55.99 | element 3, asphere |
| 7 | -0.686000561359 | 0.270250457 | air | asphere |
| 8 | 4.81815485095 | 0.30232429 | 1.5445 / 55.99 | element 4, asphere |
| 9 | 0.733241118107 | 0.488520207 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 0.12028083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.15861 | 3.48647E-01 | 1.11979E+00 | -1.0643E+01 | 3.78249E+01 | -5.68448E+01 | 7.34951E+00 |
| 3 | -11.2053 | -1.963E-01 | -1.6496E-01 | -4.26903E+00 | 1.06562E+01 | -2.5796E+01 | 1.42097E+01 |
| 4 | 22.0287 | -6.05471E-01 | -6.93379E-01 | -1.19606E+00 | -9.87553E+00 | 4.83148E+01 | -1.84982E+01 |
| 5 | 10.5054 | -1.78057E-01 | -9.08795E-01 | 2.74587E+00 | -8.91092E+00 | 1.96838E+01 | -1.14719E+01 |
| 6 | -22.0688 | 1.39338E-01 | -1.12771E-01 | 9.27513E-01 | -3.53807E+00 | 5.77991E+00 | -3.58607E+00 |
| 7 | -0.838824 | 5.56899E-01 | -7.86932E-01 | 1.77561E+00 | 4.82282E-02 | -2.30401E+00 | 1.20945E+00 |
| 8 | 3.74912 | -5.77876E-01 | 6.91069E-01 | -5.72752E-01 | 3.69613E-01 | -1.47509E-01 | 2.44073E-02 |
| 9 | -5.16702 | -3.33222E-01 | 3.62537E-01 | -2.83508E-01 | 1.33009E-01 | -3.40362E-02 | 3.58926E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
