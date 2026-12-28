# Miniature camera lens, 6 elements, 4.61 mm, f/2

- lens: US8861095B2/example-2
- source: US8861095B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.61 mm at f/2, with a half field of 32.7 degrees.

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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.713 | 0.761 | 1.535 / 56.1 | element 1, asphere |
| 2 | 70.172 | 0.058 | air | stop, asphere |
| 3 | 7.625 | 0.309 | 1.6355 / 24 | element 2, asphere |
| 4 | 2.638 | 0.723 | air | asphere |
| 5 | 8.695 | 0.317 | 1.6355 / 24 | element 3, asphere |
| 6 | 6.886 | 0.189 | air | asphere |
| 7 | -14.611 | 0.498 | 1.535 / 56.1 | element 4, asphere |
| 8 | -20.256 | 0.052 | air | asphere |
| 9 | -6.014 | 0.348 | 1.535 / 56.1 | element 5, asphere |
| 10 | -5.126 | 0.141 | air | asphere |
| 11 | 1.836 | 0.901 | 1.535 / 56.1 | element 6, asphere |
| 12 | 1.469 | 0.25 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.737E-03 | -2.527E-02 | 5.628E-02 | -6.839E-02 | 4.299E-02 | -1.158E-02 | 0 |
| 2 | 0 | -1.023E-01 | 2.115E-01 | -2.394E-01 | 1.602E-01 | -6.154E-02 | 9.655E-03 | 0 |
| 3 | 0 | -1.635E-01 | 2.984E-01 | -3.331E-01 | 2.42E-01 | -1.058E-01 | 2.218E-02 | 0 |
| 4 | 0 | -7.844E-02 | 1.435E-01 | -1.608E-01 | 1.551E-01 | -9.688E-02 | 3.168E-02 | 0 |
| 5 | 0 | -9.312E-02 | -1.363E-02 | 5.838E-02 | -2.007E-01 | 1.697E-01 | -4.926E-02 | 0 |
| 6 | 0 | -1.823E-01 | 1.779E-01 | -1.456E-01 | 4.276E-02 | 0 | 0 | 0 |
| 7 | 0 | -4.409E-01 | 5.705E-01 | -3.472E-01 | 1.071E-01 | -1.299E-02 | 0 | 0 |
| 8 | 0 | -4.68E-01 | 6.624E-01 | -6.818E-01 | 4.797E-01 | -2.026E-01 | 4.589E-02 | -4.276E-03 |
| 9 | 0 | 3.261E-01 | -2.92E-01 | 1.097E-01 | -1.424E-02 | -4.195E-03 | 1.887E-03 | -2.101E-04 |
| 10 | 0 | 3.433E-01 | -2.584E-01 | 8.531E-02 | -6.981E-03 | -4.528E-03 | 1.434E-03 | -1.26E-04 |
| 11 | -0.8377 | -2.882E-01 | 1.513E-01 | -4.549E-02 | 5.229E-03 | 1.543E-04 | -2.335E-05 | -4.869E-06 |
| 12 | -6.143 | -6.398E-02 | 9.073E-03 | 4.646E-03 | -3.459E-03 | 9.031E-04 | -1.084E-04 | 5.005E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
