# Miniature camera lens, 6 elements, 3.392 mm, f/2

- lens: US11262531B2/embodiment-2
- source: US11262531B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.392
- f_number: 2
- half_field_deg: 40.755
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.392 mm at f/2, with a half field of
40.755 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.209 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.606 | 0.499 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 3.53 | 0.074 | air | asphere |
| 3 | 381.436 | 0.285 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -41.713 | 0.254 | air | asphere |
| 5 | 1103.683 | 0.53 | 1.661 / 20.53 | element 3, asphere |
| 6 | 3.057 | 0.104 | air | asphere |
| 7 | -14.979 | 0.382 | 1.7504 / 44.94 | element 4, asphere |
| 8 | -1.892 | 0.377 | air | asphere |
| 9 | 9.098 | 0.29 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -14.097 | 0.494 | air | asphere |
| 11 | 3.655 | 0.374 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 1.156 | 0.54 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -14.3 | 5.63E-01 | -1.37E+00 | 2.65E+00 | -2.56E+00 | -5.45E-01 | 5.55E+00 | -8.95E+00 | 6.82E+00 | -2E+00 |
| 2 | -8.09 | -1.3E-01 | 1.61E-02 | 7.97E-02 | 4.93E-01 | -1.3E+00 | -3.7E-01 | 8.32E-01 | 5.84E-01 | -4.64E-01 |
| 3 | -399 | -3.04E-01 | 3.38E-01 | 6.28E-01 | -1.58E+00 | -3.94E+00 | 2.24E+01 | -3.62E+01 | 2.23E+01 | -3.48E+00 |
| 4 | -228 | -2.46E-01 | 1.82E-01 | 1.46E+00 | -3.71E+00 | -5.24E+00 | 5.27E+01 | -1.15E+02 | 1.06E+02 | -3.75E+01 |
| 5 | 396 | -5.04E-01 | 1.48E-01 | 2.58E+00 | -1.17E+01 | 2.45E+01 | -1.41E+01 | -3.26E+01 | 5.93E+01 | -2.86E+01 |
| 6 | 4.44 | -1.77E-01 | -2.18E-01 | 6.4E-01 | -7.99E-01 | 3.53E-01 | 2.7E-01 | -4.49E-01 | 2.25E-01 | -4.02E-02 |
| 7 | -400 | 7.7E-02 | -8.4E-02 | 5.19E-02 | 3.39E-02 | -2.37E-02 | -2.88E-02 | 7.22E-03 | 1.51E-02 | -6.24E-03 |
| 8 | -17.3 | -3E-01 | 6.27E-01 | -9.38E-01 | 1E+00 | -5.1E-01 | -8.06E-03 | 1.23E-01 | -4.79E-02 | 5.74E-03 |
| 9 | -400 | -4.29E-02 | -2.21E-03 | 1.41E-03 | 1.75E-06 | 4.7E-05 | 9.05E-05 | 3.73E-05 | 1.06E-06 | -7.6E-06 |
| 10 | -367 | -7.37E-02 | 4.44E-02 | -7.63E-03 | -8.68E-04 | 1.28E-04 | 6.26E-05 | 5.34E-06 | -4.14E-08 | -8.71E-07 |
| 11 | -128 | -3.12E-01 | 1.9E-01 | -5.55E-02 | 9.11E-03 | -6.58E-04 | -2.44E-04 | 7.15E-05 | 1.88E-06 | -1.39E-06 |
| 12 | -9.59 | -1.18E-01 | 5.46E-02 | -1.46E-02 | 2.07E-03 | -3.53E-05 | -3.67E-05 | 3.54E-06 | 2.61E-07 | -3.71E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.392 | mm | 0.0136 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
