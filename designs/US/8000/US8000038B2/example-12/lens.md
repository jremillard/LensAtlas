# Miniature camera lens, 3 elements, 2.973 mm, f/2.8

- lens: US8000038B2/example-12
- source: US8000038B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.973
- f_number: 2.8
- half_field_deg: 30.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 4 aspheric surfaces. The focal length
is 2.973 mm at f/2.8, with a half field of 30.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.934 | 0.362 | 1.48749 / 70.45 | element 1, asphere |
| 2 | infinity | 0.427 | 1.68855 / 47.43 | stop |
| 3 | infinity | 0.074 | 1.68893 / 31.16 | element 2 |
| 4 | 2.194 | 0.726 | air | asphere |
| 5 | 4.356 | 1.106 | 1.53048 / 55.72 | element 3, asphere |
| 6 | 6.134 | 0.728 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0178 | -2.99E-03 | 1.01E-01 | -6.96E-03 | -3.67E-01 | -4.39E-01 | 3.39E+00 |
| 4 | 6.32 | 1.17E-01 | 2.15E-01 | 1.7E-01 | 1.01E+00 | 9.13E-01 | -3.45E+00 |
| 5 | -45.2 | -7.05E-02 | -2.74E-02 | -9.45E-03 | 2.67E-03 | 6.76E-03 | 2.96E-03 |
| 6 | -9.45 | -3.51E-02 | -7.32E-03 | -1.25E-02 | 1.77E-03 | -6.39E-04 | 2.11E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.973 | mm | 0.0119 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Table 23 prints the mark "(ape)" of the stop at surface 1 and the asterisk of the asphere at
  surface 2. In the nearly equal fifth example, and in the list of aspheres, it is the other way
  round. The stop is taken at surface 2.
