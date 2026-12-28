# Miniature camera lens, 3 elements, 1.85 mm, f/2.4

- lens: US8941930B2/example-4
- source: US8941930B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2.4
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.85 mm at f/2.4, with a half field of
34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.263 | 0.379 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -45.882 | 0.344 | air | asphere |
| 3 | -0.765 | 0.258 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.833 | 0.273 | air | asphere |
| 5 | 0.777 | 0.558 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.596 | 0.3 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.53 | 1.523E+00 | -9.771E+00 | 2.63E+01 | 9.158E+01 | -5.637E+02 | 0 | 0 |
| 2 | 0 | -2.611E-01 | 2.934E+00 | -3.516E+01 | 1.444E+02 | -2.798E+02 | 0 | 0 |
| 3 | -2.055 | -1.796E-01 | -3.095E+01 | 3.744E+02 | -2.302E+03 | 8.123E+03 | -1.578E+04 | 1.322E+04 |
| 4 | 0 | -2.285E+00 | 1.334E+01 | -6.756E+01 | 2.465E+02 | -3.452E+02 | -2.311E+02 | 7.899E+02 |
| 5 | -17.63 | -8.76E-01 | 2.492E+00 | -4.864E+00 | 5.28E+00 | -1.898E+00 | -9.251E-01 | 0 |
| 6 | -6.056 | -4.947E-01 | 9.539E-01 | -1.063E+00 | 2.89E-01 | 4.546E-01 | -3.897E-01 | 8.271E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
