# Camera lens, 4 elements, 4.3 mm, f/2.4

- lens: US8498064B2/embodiment-5
- source: US8498064B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.4
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements and 8 aspheric surfaces. The focal length is 4.3 mm at f/2.4, with a half field of 34.3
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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.171 | air | stop |
| 2 | 1.829 | 0.767 | 1.535 / 56.3 | element 1, asphere |
| 3 | -7.518 | 0.03 | air | conic, asphere |
| 4 | -38.943 | 0.501 | 1.635 / 23.9 | element 2, asphere |
| 5 | 3.362 | 0.817 | air | asphere |
| 6 | -5.65 | 0.865 | 1.535 / 56.3 | element 3, conic, asphere |
| 7 | -1.983 | 0.22 | air | asphere |
| 8 | 3.026 | 0.7 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.184 | 0.35 | air | asphere |
| 10 | infinity | 0.15 | 1.518 / 64.1 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.2 | 0 | 2.12E-01 | 0 | -2.4E-01 | 0 | 2.01E-01 | 0 | -8.34E-02 | 0 |
| 3 | 9.49 | 0 | 3.59E-02 | 0 | -9.42E-02 | 0 | 1.09E-01 | 0 | -4.57E-02 | 0 |
| 4 | 0 | 1.28E-02 | 2.24E-02 | 4.24E-04 | -3.92E-02 | -1.89E-02 | 7.96E-02 | 2.53E-02 | -4.05E-02 | 0 |
| 5 | 1.36 | 4.98E-03 | 2.59E-02 | 1.35E-02 | -7.45E-03 | -1.17E-03 | 2.02E-02 | -2.25E-02 | 2.36E-02 | 0 |
| 6 | 2.33 | -3.41E-02 | 8.86E-02 | -1.1E-01 | 1.51E-02 | -3.28E-03 | 2.03E-02 | 1.51E-03 | -8.52E-03 | 0 |
| 7 | -2.82 | -1.17E-01 | 6.98E-03 | 1.05E-01 | -1.12E-01 | 2.68E-02 | -3.42E-03 | 1.24E-02 | 2.85E-03 | -4.32E-03 |
| 8 | -10 | -1.25E-01 | -1.74E-01 | 9.93E-02 | 8.63E-03 | 4.3E-03 | -3.4E-03 | -1.81E-03 | -9.12E-05 | 2.33E-04 |
| 9 | -3.88 | -2.53E-02 | -1.78E-01 | 1.48E-01 | -3.54E-02 | -5.47E-03 | 1.88E-03 | 8.17E-04 | -2.44E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of aspheric terms has columns from the 3rd to the 11th order. Surfaces 2 and 3 fill only
  the even ones, 4, 6, 8 and 10; the picture is sharp this way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
