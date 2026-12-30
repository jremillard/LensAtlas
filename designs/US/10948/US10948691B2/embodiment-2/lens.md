# Miniature camera lens, 6 elements, 4.172 mm, f/2

- lens: US10948691B2/embodiment-2
- source: US10948691B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.172
- f_number: 2
- half_field_deg: 40.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.172 mm at f/2, with a half field of
40.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.304 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.845 | 0.413 | 1.6683 / 56.3 | element 1, asphere |
| 2 | 2.692 | 0.26 | air | asphere |
| 3 | 3.281 | 0.415 | 1.514 / 56.8 | element 2, asphere |
| 4 | 6.615 | 0.28 | air | asphere |
| 5 | 83.557 | 0.235 | 1.639 / 20.5 | element 3, asphere |
| 6 | 83.465 | 0.216 | air | asphere |
| 7 | -3 | 0.563 | 1.7057 / 52.68 | element 4, asphere |
| 8 | -1.611 | 0.078 | air | asphere |
| 9 | -1.642 | 0.25 | 2.0025 / 25.6 | element 5, asphere |
| 10 | -3.511 | 0.266 | air | asphere |
| 11 | 1.464 | 0.935 | 1.6018 / 35.24 | element 6, asphere |
| 12 | 1.572827 | 0.703 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.687 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.532 | -1.04E-02 | 8.25E-03 | -1.25E-02 | 1.34E-02 | -9.69E-03 | 3.22E-03 | -3.65E-04 |
| 2 | 0.858 | -9.32E-03 | -1.86E-03 | 3.61E-03 | -7.09E-04 | -8.4E-03 | 6.64E-03 | -2.5E-03 |
| 3 | -16.7 | 1.28E-02 | -4.53E-02 | -2.15E-03 | 3.45E-02 | -6.51E-02 | 3.15E-02 | -4.73E-03 |
| 4 | 5.3 | -5.75E-02 | -3.7E-02 | -3.24E-02 | 5.45E-02 | -6.1E-02 | 2.49E-02 | -8.21E-04 |
| 5 | 0 | -7.94E-02 | -4.35E-02 | -5.38E-02 | -5.42E-03 | 2.64E-02 | 3.23E-03 | -2.35E-03 |
| 6 | 0 | -4.12E-02 | 4.79E-02 | -1.42E-01 | 1.49E-01 | -8.77E-02 | 2.09E-02 | 8.8E-04 |
| 7 | 3.97 | -2.95E-02 | 3.58E-02 | 6.68E-02 | -5.69E-02 | -1.13E-02 | 2.21E-02 | -4.17E-03 |
| 8 | -0.268 | 1.1E-02 | -3.89E-02 | 5.49E-02 | -3.71E-02 | 1.61E-02 | -2.48E-03 | 1.88E-04 |
| 9 | -4.27 | 1.94E-02 | -1.87E-01 | 3.65E-01 | -4.35E-01 | 3.04E-01 | -1.11E-01 | 1.6E-02 |
| 10 | -4.09 | -1.6E-01 | 2.42E-01 | -2.57E-01 | 1.71E-01 | -6.39E-02 | 1.23E-02 | -9.64E-04 |
| 11 | -8.99 | -1.6E-01 | 3.09E-02 | -2.02E-03 | -2.71E-04 | 1.18E-05 | 7.23E-06 | -6.61E-07 |
| 12 | -4.51 | -1.13E-01 | 1.7E-02 | -2.94E-03 | 3.06E-04 | -1.68E-05 | 4.41E-07 | -9.47E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.172143734 | mm | 0.0167 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-1.60E-01),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.
