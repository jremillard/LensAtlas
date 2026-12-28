# Miniature camera lens, 4 elements, 4.62 mm, f/2.8

- lens: US8477434B2/example-3
- source: US8477434B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2.8
- half_field_deg: 31.87
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.62 mm at f/2.8, with a half field of 31.87 degrees.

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
- Half field: 31.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2 | 0.8 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -2.97 | 0.05 | air | asphere |
| 4 | 85 | 0.32 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.8 | 1.2 | air | asphere |
| 6 | -2.65 | 0.41 | 1.585 / 29 | element 3, asphere |
| 7 | -2.58 | 0.05 | air | asphere |
| 8 | 0.97 | 0.45 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.89 | 0.65 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.0485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.569862 | -3.582961E-02 | -5.514193E-02 | 2.111546E-02 | -2.100983E-02 | 0 | 0 | 0 |
| 3 | -34.48672 | -6.360458E-02 | -9.427583E-03 | 9.524746E-02 | -6.873108E-02 | 0 | 0 | 0 |
| 4 | 2982.38 | -1.418555E-02 | 2.586552E-03 | 1.13057E-01 | -2.629102E-02 | -5.544998E-02 | 1.816254E-02 | 0 |
| 5 | -7.256649 | 5.014734E-02 | 2.040062E-02 | 2.801411E-02 | -7.373615E-02 | 1.620376E-01 | -1.064979E-01 | 0 |
| 6 | -56.49491 | 5.512272E-02 | -5.927976E-02 | -3.831064E-03 | -1.9207E-03 | 2.760719E-05 | 2.590711E-03 | -1.48451E-03 |
| 7 | 0.8337932 | 9.156358E-02 | -3.623063E-02 | -1.090108E-02 | 2.123807E-03 | 9.363177E-04 | 4.993016E-05 | -9.772932E-05 |
| 8 | -3.922049 | -8.85696E-02 | 2.891737E-03 | 3.554763E-03 | -1.09778E-04 | -4.482765E-05 | -1.323961E-05 | 2.318158E-06 |
| 9 | -3.004436 | -1.04505E-01 | 2.512839E-02 | -3.446471E-03 | 1.329201E-05 | 4.482654E-05 | -1.526123E-06 | -1.704036E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
