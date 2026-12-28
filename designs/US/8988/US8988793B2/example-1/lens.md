# Miniature camera lens, 5 elements, 3.981 mm, f/2.31

- lens: US8988793B2/example-1
- source: US8988793B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.981
- f_number: 2.31
- half_field_deg: 32.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.981 mm at f/2.31, with a half field of 32.16 degrees.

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
- Half field: 32.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.637 | 0.6 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | -32.616 | 0.05 | air | asphere |
| 3 | 6.151 | 0.32 | 1.6142 / 26 | element 2, asphere |
| 4 | 1.956 | 0.393 | air | asphere |
| 5 | 11.05 | 0.436 | 1.5346 / 56 | element 3, asphere |
| 6 | 577.451 | 0.368 | air | asphere |
| 7 | -15.454 | 0.4 | 1.6142 / 26 | element 4, asphere |
| 8 | -18.961 | 0.157 | air | asphere |
| 9 | 1.508 | 0.696 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.256 | 0.235 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.12 |  |
| 12 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.872E-03 | -1.595E-03 | 2.064E-02 | -2.88E-02 | 0 | 0 | 0 |
| 2 | 0 | -7.666E-02 | 2.609E-01 | -3.765E-01 | 1.617E-01 | 0 | 0 | 0 |
| 3 | 0 | -1.611E-01 | 4.112E-01 | -6.07E-01 | 3.079E-01 | 0 | 0 | 0 |
| 4 | 0 | -9.785E-02 | 2.488E-01 | -3.216E-01 | 1.681E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.15E-01 | 1.621E-01 | -9.68E-02 | 2.778E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.711E-01 | 2.129E-01 | -2.767E-01 | 2.476E-01 | -1.092E-01 | 1.524E-02 | 3.922E-03 |
| 7 | 0 | 1.025E-01 | -1.608E-01 | 8.611E-02 | -2.751E-02 | -4.373E-03 | 1.437E-03 | 2.803E-05 |
| 8 | 0 | -3.79E-02 | 6.322E-02 | -4.773E-02 | 1.355E-02 | -3.741E-03 | 1.293E-03 | -1.694E-04 |
| 9 | -3.022 | -3.313E-01 | 1.694E-01 | -4.558E-02 | 1.782E-03 | 9.158E-04 | 1.85E-04 | -5.656E-05 |
| 10 | -3.401 | -1.661E-01 | 7.946E-02 | -3.006E-02 | 7.85E-03 | -1.649E-03 | 2.468E-04 | -1.788E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.981 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
