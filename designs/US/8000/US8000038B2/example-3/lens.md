# Optical disc lens or collimator, 4 elements, 2.895 mm, f/2.8

- lens: US8000038B2/example-3
- source: US8000038B2
- example: Example 3, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.895
- f_number: 2.8
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.895 mm at f/2.8, with a half field of 31.15 degrees.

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
- Half field: 31.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.938 | 0.31 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.379 | 1.4875 / 70.42 |  |
| 3 | infinity | 0.1 | 1.5737 / 29 | element 2 |
| 4 | 1.74 | 0.734 | air | asphere |
| 5 | 3.356 | 0.124 | 1.5071 / 54 | element 3, asphere |
| 6 | infinity | 0.303 | 1.48752 / 70.42 |  |
| 7 | infinity | 0.416 | 1.5071 / 54 | element 4 |
| 8 | 4.23 | 0.81 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.00323 | -5.96E-03 | 9.1E-02 | -3.15E-02 | -3.97E-01 | -4.04E-01 | 3.91E+00 |
| 4 | 5.82 | 1.04E-01 | 1.63E-01 | -3.99E-02 | 1.97E-01 | 2.73E-01 | -7.07E-01 |
| 5 | -44.1 | -6.96E-02 | -2.97E-02 | -9.84E-03 | 4.86E-03 | 7.38E-03 | 2.52E-03 |
| 8 | -58.7 | -3.94E-02 | -7.25E-03 | -1.25E-02 | 1.82E-03 | -6.82E-04 | 1.41E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.895 | mm | 0.0116 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
