# Miniature camera lens, 3 elements, 1.68 mm, f/2.4

- lens: US8792186B2/example-2
- source: US8792186B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2.4
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.68 mm at f/2.4, with a half field of
37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.135 | 0.351 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -117.527 | 0.442 | air | asphere |
| 3 | -0.959 | 0.281 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.899 | 0.005 | air | asphere |
| 5 | 0.651 | 0.324 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.539 | 0.27 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.069 | 2.647E-02 | 1.627E+00 | -2.567E+01 | 6.528E+01 | 6.762E+01 | 6.679E+02 | 0 |
| 2 | -1596000 | 1.385E-01 | -4.499E+00 | 1.158E+01 | -2.136E+01 | 5.638E+01 | -1.319E+02 | 0 |
| 3 | -20.67 | -7.233E-02 | 6.855E+00 | -9.09E+01 | 4.875E+02 | -1.482E+03 | 2.737E+03 | -2.398E+03 |
| 4 | 0.822 | 1.261E+00 | -2.709E+00 | 8.778E-01 | 1.052E+01 | 6.771E+00 | 1.332E+01 | -1.343E+01 |
| 5 | -3.221 | -9.481E-01 | -7.728E-01 | 4.424E-01 | 2.333E+00 | -1.579E-01 | -1.13E+00 | -4.095E-01 |
| 6 | -2.418 | -1.019E+00 | 9.923E-01 | -5.627E-01 | -3.929E-02 | -1.231E-01 | 5.042E-01 | -3.064E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
