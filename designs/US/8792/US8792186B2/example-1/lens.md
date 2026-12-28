# Miniature camera lens, 3 elements, 1.54 mm, f/2.4

- lens: US8792186B2/example-1
- source: US8792186B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.4
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.54 mm at f/2.4, with a half field of
39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.994 | 0.43 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -122.694 | 0.327 | air | asphere |
| 3 | -1.105 | 0.269 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -1.024 | 0.045 | air | asphere |
| 5 | 0.596 | 0.267 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.504 | 0.27 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.452 | 1.166E-01 | 1.584E+00 | -2.089E+01 | 3.423E+01 | -5.938E+02 | 5.115E+03 | 0 |
| 2 | 0 | 2.511E-01 | -7.503E+00 | 5.877E+00 | 1.418E+01 | 2.434E+02 | -1.55E+03 | 0 |
| 3 | -32.39 | -3.275E-01 | 5.472E+00 | -9.507E+01 | 4.654E+02 | -1.601E+03 | 2.496E+03 | -1.178E+03 |
| 4 | 0.901 | 1.547E+00 | -4.148E+00 | -1.371E+00 | 1.103E+01 | 9.838E+00 | 1.64E+01 | -2.127E+01 |
| 5 | -1.707 | -1.048E+00 | -6.193E-01 | 6.707E-01 | 2.123E+00 | -8.898E-01 | -1.673E+00 | 4.821E-01 |
| 6 | -1.629 | -1.271E+00 | 1.2E+00 | -5.576E-01 | -9.666E-02 | -1.333E-01 | 5.41E-01 | -3.105E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
