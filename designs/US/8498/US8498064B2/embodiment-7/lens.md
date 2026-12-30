# Camera lens, 4 elements, 4.3 mm, f/2.4

- lens: US8498064B2/embodiment-7
- source: US8498064B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.4
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements and 8 aspheric surfaces. The focal length is 4.3 mm at f/2.4, with a half field of 34.4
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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.154 | air | stop |
| 2 | 1.855 | 0.723 | 1.535 / 56.3 | element 1, asphere |
| 3 | -6.475 | 0.038 | air | conic, asphere |
| 4 | -50.724 | 0.597 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.319 | 0.806 | air | asphere |
| 6 | -4.834 | 0.918 | 1.535 / 56.3 | element 3, conic, asphere |
| 7 | -1.566 | 0.176 | air | asphere |
| 8 | 3.354 | 0.63 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.986 | 0.362 | air | asphere |
| 10 | infinity | 0.1 | 1.518 / 64.1 |  |
| 11 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.2 | 0 | 1.96E-01 | 0 | -2.35E-01 | 0 | 1.9E-01 | 0 | -8.2E-02 | 0 |
| 3 | 9.49 | 0 | 3.2E-02 | 0 | -8.95E-02 | 0 | 9.7E-02 | 0 | -4E-02 | 0 |
| 4 | 0 | 1.15E-02 | 3.1E-02 | -1.19E-03 | -3.66E-02 | -1.51E-02 | 7.19E-02 | 2.58E-02 | -3.57E-02 | 0 |
| 5 | 1.36 | -4.29E-04 | 3.71E-02 | 1.49E-02 | -9.42E-03 | -6.09E-03 | 1.25E-02 | -1.62E-02 | 2.9E-02 | 0 |
| 6 | 5.53 | -2.26E-02 | 9.46E-02 | -1.19E-01 | 1.54E-03 | 3.45E-03 | 2.69E-02 | 2.96E-03 | -1.69E-02 | 0 |
| 7 | -7.23 | -1.62E-01 | 3.48E-03 | 9.9E-02 | -9.37E-02 | 2.16E-02 | -3.78E-03 | 9.4E-03 | 2.17E-03 | -3.04E-03 |
| 8 | -8.33 | -1.98E-01 | -1.2E-01 | 9.13E-02 | 5.99E-03 | 3.43E-03 | -2.8E-03 | -1.48E-03 | -7.9E-05 | 2.04E-04 |
| 9 | -4.52 | -4.33E-02 | -1.32E-01 | 1.14E-01 | -2.78E-02 | -3.34E-03 | 8.5E-04 | 6.44E-04 | -1.51E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the term of 8th order of surface 9 as 8.50E-03. Only 8.50E-04 gives a sharp
  picture over the field (the sister lenses have 1.9E-03 and 1.2E-03), so the power of ten is taken
  as a misprint.
- The table of aspheric terms has columns from the 3rd to the 11th order. Surfaces 2 and 3 fill only
  the even ones, 4, 6, 8 and 10; the picture is sharp this way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
