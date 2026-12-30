# Camera lens, 5 elements, 4.1 mm, f/2.4

- lens: US9001438B2/example-4
- source: US9001438B2
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.4
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.1 mm at f/2.4, with a half field of
34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.442 | 0.517 | 1.535 / 56.3 | element 1, asphere |
| 2 | -7.985 | 0.04 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 36.736 | 0.35 | 1.535 / 56.3 | element 2, asphere |
| 5 | 47.42 | 0.04 | air | asphere |
| 6 | 4.213 | 0.3 | 1.615 / 25.6 | element 3, asphere |
| 7 | 2.003 | 0.759 | air | asphere |
| 8 | -3.547 | 0.696 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.476 | 0.111 | air | asphere |
| 10 | 1.797 | 0.55 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.976 | 0.738 | air | asphere |
| 12 | infinity | 0.15 | 1.518 / 64.1 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.06E+01 | 0 | 6.13E-02 | 0 | -8.07E-02 | 0 | 6.18E-02 | 0 |
| 2 | -1.00E+01 | 0 | -3.80E-02 | 0 | 9.57E-02 | 0 | -1.31E-01 | 0 |
| 4 | 1.00E+01 | 0 | -2.37E-02 | 0 | 6.15E-02 | 0 | -9.03E-02 | 0 |
| 5 | 9.30E+00 | 0 | -1.90E-01 | 0 | 1.67E-01 | 0 | -9.84E-02 | 0 |
| 6 | 1.95E-01 | 0 | -1.56E-01 | 0 | 8.37E-02 | 0 | 1.14E-01 | 0 |
| 7 | 1.35E+00 | 2.78E-02 | -7.89E-02 | -8.99E-03 | -8.35E-04 | 1.42E-02 | 5.12E-02 | 2.66E-02 |
| 8 | 1.42E+00 | 1.59E-02 | 1.24E-01 | -9.15E-02 | 2.91E-03 | -3.96E-03 | 5.80E-03 | 1.78E-02 |
| 9 | -8.07E+00 | -1.33E-01 | 5.98E-02 | 7.90E-02 | -9.71E-02 | 3.74E-02 | -1.23E-02 | 5.49E-03 |
| 10 | -4.21E+00 | -1.44E-01 | 2.02E-02 | 1.97E-02 | -4.11E-02 | 2.40E-02 | 3.94E-03 | -5.74E-03 |
| 11 | -4.82E+00 | -5.53E-03 | -8.35E-02 | 3.74E-02 | -2.01E-03 | -4.23E-04 | -7.93E-04 | -1.85E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -3.32E-02 | 0 | 0 |
| 2 | 4.50E-02 | 0 | 0 |
| 4 | -5.12E-03 | 0 | 0 |
| 5 | 7.36E-03 | 0 | 0 |
| 6 | -8.38E-02 | 0 | 0 |
| 7 | -5.55E-02 | 0 | 0 |
| 8 | -2.99E-02 | 1.85E-02 | -5.71E-03 |
| 9 | 4.13E-03 | -2.27E-03 | -5.54E-04 |
| 10 | 1.06E-03 | 0 | 0 |
| 11 | 1.59E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
