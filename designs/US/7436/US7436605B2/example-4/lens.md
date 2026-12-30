# Wide-angle lens, 3 elements, 1.84 mm, f/2.8

- lens: US7436605B2/example-4
- source: US7436605B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: 2.8
- half_field_deg: 54.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and camera apparatus". It has
3 elements and 6 aspheric surfaces. The focal length is 1.84 mm at f/2.8, with a half field of 54.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.22 | 1.21 | 1.50869 / 56 | element 1, asphere |
| 2 | 0.93 | 1.81 | air | asphere |
| 3 | 1.63 | 1.52 | 1.58362 / 30.2 | element 2, asphere |
| 4 | -4 | 0.2 | air | asphere |
| 5 | infinity | 0.53 | air | stop |
| 6 | -60.8 | 1.94 | 1.50869 / 56 | element 3, asphere |
| 7 | -3.1 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1511 | 3.97E-02 | -3.17E-02 | 3.64E-03 | 6.77E-03 | -3.29E-03 | 4.39E-04 | 3.17E-05 |
| 2 | -0.9051 | -3.42E-02 | 8.29E-03 | -1.6E-02 | 7.15E-03 | 1.71E-03 | -1.71E-03 | 3.99E-03 |
| 3 | -0.9745 | 1.54E-02 | -7.32E-03 | -2.25E-02 | -6.32E-03 | 1.86E-02 | 5.49E-03 | -1.11E-02 |
| 4 | -2431 | -1.91E-01 | 1.02E-01 | 2.34E-02 | -5.37E-02 | 2.55E-02 | 7.41E-02 | -2.19E-01 |
| 6 | -861000000001 | 1.06E-01 | -3.23E-01 | 4.83E-02 | 4.47E-02 | 1.32E-01 | -5.54E-02 | -2.61E-01 |
| 7 | -153 | -2.69E-01 | 2.05E-01 | -3.34E-02 | 6.34E-03 | -2.8E-02 | 3.38E-03 | 4.63E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -8.53E-06 | -1.57E-08 | -1.34E-08 | -5.33E-09 | -1.45E-09 | -1.58E-10 | 1.12E-10 |
| 2 | -1.66E-03 | 5.94E-04 | 1.28E-04 | -1.98E-05 | -7.8E-05 | -7.71E-05 | -5.92E-05 |
| 3 | -1.63E-03 | 5.4E-04 | -1.18E-04 | -4.57E-04 | -5.04E-04 | -3.18E-04 | 2.04E-05 |
| 4 | 8.71E-02 | 3.51E-03 | 8.66E-03 | -8.75E-03 | -9.68E-03 | -4.48E-02 | 3.74E-04 |
| 6 | 5.09E-01 | -1.69E-02 | -4.36E-01 | -5.79E-01 | -4.28E-01 | 5.4E-02 | 8.71E-01 |
| 7 | -3.24E-03 | 8.75E-04 | 5.66E-04 | 3.13E-04 | 3.49E-05 | -7.53E-05 | -1.46E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -3.9E-12 | 2.54E-13 | 6.47E-13 | 4.23E-13 |
| 2 | -1.63E-05 | -5.15E-06 | 2.19E-06 | 6.5E-06 |
| 3 | -2.32E-04 | -1.25E-04 | 9.63E-06 | 1.53E-04 |
| 4 | 2.04E-02 | 1.31E-01 | 1.29E-01 | -1.12E-01 |
| 6 | 5.87E-01 | 2.49E-01 | -3.18E-01 | -4.15E-01 |
| 7 | -3.54E-06 | -1.13E-06 | 2.55E-06 | 7.31E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
