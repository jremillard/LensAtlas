# Miniature camera lens, 6 elements, 3.365 mm, f/2

- lens: US11156806B2/embodiment-2
- source: US11156806B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.365
- f_number: 2
- half_field_deg: 41.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.365 mm at f/2, with a half field of
41.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.79 | 0.589 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 1.923 | 0.055 | air | asphere |
| 3 | 3.04 | 0.21 | 1.5444 / 55.82 | element 2, asphere |
| 4 | 15.117 | 0.255 | air | asphere |
| 5 | 15.343 | 0.413 | 1.661 / 20.53 | element 3, asphere |
| 6 | 3.612 | 0.141 | air | asphere |
| 7 | -6.478 | 0.404 | 1.7504 / 44.94 | element 4, asphere |
| 8 | -1.829 | 0.514 | air | asphere |
| 9 | 25.666 | 0.713 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -11.498 | 0.258 | air | asphere |
| 11 | 4.058 | 0.367 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 1.786 | 0.54 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.9 | 5.09E-01 | -1.36E+00 | 2.65E+00 | -2.6E+00 | -6.52E-01 | 5.65E+00 | -8.61E+00 | 7.13E+00 | -2.69E+00 |
| 2 | -5.68 | -2.42E-01 | 8.91E-02 | 9.68E-02 | 5.92E-01 | -1.48E+00 | -6.18E-01 | 7.33E-01 | 6.09E-01 | -1.11E-01 |
| 3 | -80.4 | -2.79E-01 | 2.5E-01 | 8.24E-01 | -1.32E+00 | -4.04E+00 | 1.98E+01 | -3.73E+01 | 3.28E+01 | -1.15E+01 |
| 4 | -340 | -2.41E-01 | 9.94E-02 | 1.67E+00 | -4.02E+00 | -5.91E+00 | 5.34E+01 | -1.16E+02 | 1.12E+02 | -4.18E+01 |
| 5 | -400 | -5.15E-01 | 3.32E-02 | 2.71E+00 | -1.19E+01 | 2.42E+01 | -1.42E+01 | -3.23E+01 | 5.99E+01 | -2.88E+01 |
| 6 | 6.23 | -1.23E-01 | -2.15E-01 | 5.29E-01 | -8.72E-01 | 4.95E-01 | 3.09E-01 | -5.04E-01 | 1.6E-01 | 1.45E-02 |
| 7 | -297 | 5.26E-02 | -3.74E-02 | 1.64E-02 | 1.67E-02 | -2.11E-02 | -2.32E-02 | 9.78E-03 | 1.18E-02 | -5.09E-03 |
| 8 | -16.2 | -3.07E-01 | 6.4E-01 | -9.52E-01 | 1E+00 | -5.08E-01 | -8.77E-03 | 1.22E-01 | -4.85E-02 | 6.22E-03 |
| 9 | 178 | -3.43E-02 | -6.78E-03 | 7.27E-04 | 1.48E-04 | 4.19E-05 | 4.25E-05 | 1.32E-05 | 9.38E-07 | -1.76E-06 |
| 10 | -102 | -1.08E-01 | 4.65E-02 | -1.15E-02 | -5.42E-04 | 3.92E-04 | 5.23E-05 | -1.08E-05 | -1.48E-06 | 4.99E-07 |
| 11 | -233 | -3.39E-01 | 2.07E-01 | -6.3E-02 | 9.78E-03 | -2.03E-04 | -2.2E-04 | 4.32E-05 | -3.56E-06 | 1.03E-07 |
| 12 | -30.5 | -1.14E-01 | 5.17E-02 | -1.32E-02 | 2.05E-03 | -6.28E-05 | -3.58E-05 | 3.89E-06 | 1.8E-07 | -2.97E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.365 | mm | 0.0135 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
