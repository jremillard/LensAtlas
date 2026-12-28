# Wide-angle lens, 6 elements, 0.9 mm, f/2

- lens: US11391925B2/table-5
- source: US11391925B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: 2
- half_field_deg: 109
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Young Optics Inc. from the patent "Optical lens". It has 6 elements and 8
aspheric surfaces. The focal length is 0.9 mm at f/2, with a half field of 109 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 109 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.319 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 3.105 | 1.543 | air |  |
| 3 | 4.378 | 0.484 | 1.536 / 56 | element 2, asphere |
| 4 | 0.872 | 1.651 | air | asphere |
| 5 | 3.171 | 1.301 | 1.64 / 23.5 | element 3, asphere |
| 6 | -41 | 0.358 | air | asphere |
| 7 | infinity | 0.09 | air | stop |
| 8 | 26.147 | 1.278 | 1.804 / 39.6 | element 4 |
| 9 | -2.96 | 0.181 | air |  |
| 10 | 3.357 | 0.364 | 1.64 / 23.5 | element 5, asphere |
| 11 | 0.678 | 0 | air | asphere |
| 12 | 0.678 | 2.757 | 1.536 / 56 | element 6, asphere |
| 13 | -2.164 | 0.11 | air | asphere |
| 14 | infinity | 0.33 | 1.517 / 64.2 |  |
| 15 | infinity | 0.364 | air |  |
| 16 | infinity | 0.44 | 1.517 / 64.2 |  |
| 17 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -10.7 | 8.85E-03 | -5.05E-03 | 1.28E-03 | -1.6E-04 | 9.84E-06 | -2.69E-07 |
| 4 | -0.896 | 2.26E-02 | 2.51E-02 | -1.1E-02 | 3.66E-03 | 4.51E-04 | 1.29E-03 |
| 5 | -4.39 | 3.78E-02 | 4.87E-03 | 1.92E-03 | 4.79E-04 | -6.8E-04 | 5.21E-04 |
| 6 | 0 | 3.55E-02 | 2.06E-02 | -5.22E-02 | 1.54E-01 | -2.24E-01 | 1.26E-01 |
| 10 | 0.043 | -3.4E-02 | 9.06E-03 | 1.52E-03 | 3.43E-03 | -1.16E-03 | -4.71E-03 |
| 11 | -1.25 | 2.5E-02 | 5.51E-02 | -5.04E-05 | 2.86E-03 | 2.04E-04 | -5.22E-03 |
| 12 | -1.25 | 2.5E-02 | 5.51E-02 | -5.04E-05 | 2.86E-03 | 2.04E-04 | -5.22E-03 |
| 13 | -6.38 | 1.75E-03 | 1.13E-03 | -2.17E-03 | 3.7E-04 | -3.77E-06 | -3.92E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.005 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
- Table 6's A to H multiply y^2 to y^16, so B is the 4th-order term. S11, cemented to S12 with the
  same radius, is given no coefficients and is taken to have the S12 shape; otherwise rays are lost
  at F/2. IMH = 4.01 mm is read as the image circle diameter.
