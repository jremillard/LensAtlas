# Miniature camera lens, 7 elements, 7.18 mm, f/3

- lens: US9541730B2/example-1
- source: US9541730B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.18
- f_number: 3
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.18 mm at f/3, with a half field of 29.1 degrees.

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
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.137 | 0.876 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 12.503 | 0.082 | air | asphere |
| 3 | -525.874 | 0.315 | 1.6355 / 24 | element 2, asphere |
| 4 | 8.206 | 0.602 | air | asphere |
| 5 | -116.694 | 0.856 | 1.6355 / 24 | element 3, asphere |
| 6 | 19.254 | 0.464 | air | asphere |
| 7 | -4.712 | 0.762 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -2.361 | 0.105 | air | asphere |
| 9 | 17.655 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 13.764 | 0.279 | air | asphere |
| 11 | 12.387 | 0.483 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 6.01 | 0.418 | air | asphere |
| 13 | 33.769 | 0.5 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.536 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 1.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.269E-03 | -1.041E-03 | -6.082E-04 | -1.066E-03 | 5.675E-04 | -3.136E-04 | -1.053E-04 |
| 2 | 0 | -7.459E-02 | 3.177E-02 | -1.722E-04 | -2.787E-03 | -1.5E-03 | -2.828E-04 | 2.98E-04 |
| 3 | 0 | -7.996E-02 | 6.597E-02 | -5.343E-03 | -3.986E-03 | -6.224E-04 | 5.17E-04 | 8.386E-05 |
| 4 | 0 | -2.982E-02 | 4.276E-02 | -2.541E-03 | -2.635E-03 | 1.06E-03 | 2.993E-04 | 4.11E-04 |
| 5 | 0 | -5.158E-02 | 2.715E-03 | -1.639E-03 | 1.341E-03 | 8.514E-04 | 5.026E-05 | -3.478E-05 |
| 6 | 0 | -1.784E-02 | 1.97E-03 | 2.539E-04 | -3.31E-04 | -1.014E-04 | 2.088E-04 | -4.369E-05 |
| 7 | 0 | 2.912E-02 | -7.102E-03 | 5.929E-03 | -2.531E-04 | -3.26E-03 | 1.78E-03 | -3.061E-04 |
| 8 | 0 | 8.806E-03 | 9.91E-03 | -4.654E-04 | -3.451E-03 | 2.664E-03 | -6.962E-04 | 5.407E-05 |
| 9 | 0 | -3.991E-02 | 8.162E-03 | -5.35E-03 | -9.445E-05 | 9.071E-04 | -2.112E-04 | 1.218E-05 |
| 10 | 0 | -3.411E-02 | -1.38E-03 | -6.512E-05 | 1.677E-05 | 1.676E-05 | 2.441E-06 | -6.71E-07 |
| 11 | 0 | -3.657E-02 | 9.329E-04 | 1.629E-04 | 1.382E-05 | 2.057E-06 | 3.601E-07 | -8.717E-08 |
| 12 | 0 | -1.325E-02 | -1.573E-04 | -8.403E-05 | -9.963E-07 | -1.366E-06 | -1.165E-07 | 3.426E-08 |
| 13 | 0 | -2.772E-02 | 7.343E-03 | -1.33E-03 | 1.028E-04 | -1.21E-05 | 1.664E-06 | -7.563E-08 |
| 14 | 0 | -5.223E-02 | 9.961E-03 | -1.759E-03 | 2.358E-04 | -2.025E-05 | 9.64E-07 | -2.007E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.18 | mm | 0.0287 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
