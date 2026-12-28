# Miniature camera lens, 6 elements, 3.07 mm, f/2.6

- lens: US8861099B2/example-4
- source: US8861099B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.6
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.07 mm at f/2.6, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.662 | 0.381 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | 41.707 | 0.022 | air | asphere |
| 3 | 2.729 | 0.254 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 1.756 | 0.3 | air | asphere |
| 5 | -9.263 | 0.392 | 1.5438 / 55.8 | element 3, asphere |
| 6 | -4.231 | 0.236 | air | asphere |
| 7 | -2.867 | 0.762 | 1.5438 / 55.8 | element 4, asphere |
| 8 | -1.006 | 0.045 | air | asphere |
| 9 | -1.962 | 0.3 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -2.495 | 0.052 | air | asphere |
| 11 | 3.965 | 0.472 | 1.5346 / 56.2 | element 6, asphere |
| 12 | 1.236 | 0.5 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6287 | 1.553E-02 | -3.064E-02 | -2.019E-02 | 4.296E-02 |
| 2 | 0 | -4.017E-02 | 5.553E-02 | -1.564E-01 | -1.848E-01 |
| 3 | -8.206 | -6.487E-02 | 1.051E-01 | -4.76E-02 | -2.197E-01 |
| 4 | 1.613 | -8.779E-02 | 1.183E-02 | 3.013E-02 | -3.821E-02 |
| 5 | 0 | -7.345E-02 | -4.623E-02 | 4.608E-02 | 1.44E-01 |
| 6 | 0.9088 | -4.23E-02 | 4.671E-02 | -5.657E-02 | 5.686E-02 |
| 7 | -7.126 | 1.41E-02 | -3.512E-04 | 8.811E-03 | -5.76E-03 |
| 8 | -0.9449 | 1.018E-01 | -7.723E-02 | 4.907E-02 | -8.899E-03 |
| 9 | 0.5314 | -2.14E-02 | 1.063E-02 | 2.237E-03 | 2.17E-04 |
| 10 | -1.043 | 1.871E-03 | 4.767E-04 | -4.322E-04 | 1.879E-04 |
| 11 | -16.94 | -4.537E-02 | 6.303E-03 | 2.992E-04 | -6.298E-05 |
| 12 | -5.062 | -4.149E-02 | 8.943E-03 | -1.296E-03 | 6.832E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
