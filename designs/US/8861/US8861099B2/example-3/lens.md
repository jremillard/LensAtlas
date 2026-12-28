# Miniature camera lens, 6 elements, 3.59 mm, f/2.2

- lens: US8861099B2/example-3
- source: US8861099B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.59 mm at f/2.2, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.684 | 0.431 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | 12.374 | 0.03 | air | asphere |
| 3 | 3.75 | 0.27 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 1.603 | 0.268 | air | asphere |
| 5 | 32.956 | 0.385 | 1.5438 / 55.8 | element 3, asphere |
| 6 | -3.418 | 0.486 | air | asphere |
| 7 | -2.285 | 0.758 | 1.5438 / 55.8 | element 4, asphere |
| 8 | -0.929 | 0.026 | air | asphere |
| 9 | -2.055 | 0.278 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -2.587 | 0.055 | air | asphere |
| 11 | 3.888 | 0.526 | 1.5346 / 56.2 | element 6, asphere |
| 12 | 1.071 | 0.5 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4846 | 3.116E-02 | 4.185E-03 | -1.529E-02 | 4.07E-02 |
| 2 | 0 | -2.047E-03 | 7.998E-02 | -1.036E-02 | -1.64E-02 |
| 3 | -17.46 | -5.647E-02 | 1.065E-01 | -2.79E-02 | -4.948E-02 |
| 4 | 1.24 | -1.414E-01 | 3.893E-02 | 2.92E-02 | -7.696E-02 |
| 5 | 0 | -5.042E-02 | -2.374E-02 | -7.017E-03 | 7.221E-02 |
| 6 | 1.839 | -1.899E-02 | 1.695E-02 | -6.35E-02 | 6.563E-02 |
| 7 | -2.511 | -4.25E-03 | 3.164E-03 | 5.737E-03 | -1.593E-04 |
| 8 | -1.122 | 1.245E-01 | -9.095E-02 | 4.839E-02 | -9.139E-03 |
| 9 | 0.3437 | -1.093E-02 | 2.49E-02 | -1.671E-03 | 3.762E-04 |
| 10 | 0.01564 | -4.726E-03 | 1.804E-03 | 4.641E-04 | 2.964E-04 |
| 11 | -491.6 | -3.864E-02 | 5.309E-03 | 2.892E-04 | -1.734E-05 |
| 12 | -9.61 | -3.68E-02 | 8.626E-03 | -1.122E-03 | 5.909E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
