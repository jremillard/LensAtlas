# Miniature camera lens, 3 elements, 1.49 mm, f/2.3

- lens: US8941930B2/example-2
- source: US8941930B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.49
- f_number: 2.3
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.49 mm at f/2.3, with a half field of
40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.962 | 0.417 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -27.232 | 0.242 | air | asphere |
| 3 | -0.646 | 0.238 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.707 | 0.141 | air | asphere |
| 5 | 0.762 | 0.458 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.621 | 0.19 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.67 | 1.738E+00 | -9.62E+00 | 1.964E+01 | 6.336E+01 | -3.091E+02 | 0 | 0 |
| 2 | 0 | -3.948E-01 | 1.677E+00 | -4.194E+01 | 1.39E+02 | -1.68E+02 | 0 | 0 |
| 3 | -3.154 | -2.334E-01 | -3.102E+01 | 3.822E+02 | -2.281E+03 | 8.09E+03 | -1.62E+04 | 1.3E+04 |
| 4 | 0 | -1.823E+00 | 1.533E+01 | -6.304E+01 | 2.578E+02 | -3.21E+02 | -2.372E+02 | 2.748E+02 |
| 5 | -21.01 | -7.804E-01 | 2.375E+00 | -4.839E+00 | 5.41E+00 | -1.78E+00 | -1.014E+00 | 0 |
| 6 | -5.669 | -5.298E-01 | 9.53E-01 | -1.072E+00 | 2.967E-01 | 4.616E-01 | -3.891E-01 | 7.646E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
