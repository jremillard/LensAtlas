# Optical disc lens or collimator, 4 elements, 2.955 mm, f/2.8

- lens: US8000038B2/example-1
- source: US8000038B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.955
- f_number: 2.8
- half_field_deg: 30.63
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.955 mm at f/2.8, with a half field of 30.63 degrees.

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
- Half field: 30.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.911 | 0.29 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.39 | 1.48749 / 70.44 |  |
| 3 | infinity | 0.11 | 1.5737 / 29 | element 2 |
| 4 | 1.564 | 0.684 | air | asphere |
| 5 | 3.611 | 0.115 | 1.5071 / 54 | element 3, asphere |
| 6 | infinity | 0.304 | 1.48749 / 70.44 |  |
| 7 | infinity | 0.355 | 1.5071 / 54 | element 4 |
| 8 | 5.353 | 0.928 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.00608 | -4.68E-03 | 9.08E-02 | -9.8E-02 | -5.25E-01 | -6.08E-01 | 5.71E+00 |
| 4 | 5.15 | 7.41E-02 | 1.47E-01 | 7.91E-02 | 1.48E-01 | -1.24E+00 | -1.42E+00 |
| 5 | -47.1 | -7.85E-02 | -4.45E-02 | -2.47E-02 | -3.66E-06 | 1.2E-02 | 1.39E-02 |
| 8 | 0.412 | -6.53E-02 | -2.39E-02 | -8.17E-03 | 2.68E-03 | -1.28E-03 | -5.39E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.955 | mm | 0.0118 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
