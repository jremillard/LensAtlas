# Miniature camera lens, 5 elements, 3.88 mm, f/1.99

- lens: US9823443B2/embodiment-5
- source: US9823443B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 1.99
- half_field_deg: 41.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens and imaging
apparatus including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.88
mm at f/1.99, with a half field of 41.49 degrees.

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
- Half field: 41.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.11 | 0.77 | 1.61788 / 63.44 | element 1, asphere |
| 2 | -2000 | 0.05 | air | stop, asphere |
| 3 | infinity | 0.28 | 1.6428 / 22.4 | element 2, asphere |
| 4 | 4.607 | 0.182 | air | asphere |
| 5 | -65.206 | 0.609 | 1.5441 / 56.09 | element 3, asphere |
| 6 | -5.508 | 0.487 | air | asphere |
| 7 | 3.017 | 0.392 | 1.6428 / 22.4 | element 4, asphere |
| 8 | 1.955 | 0.281 | air | asphere |
| 9 | 1.558 | 0.753 | 1.5441 / 56.09 | element 5, asphere |
| 10 | 1.412 | 0.192 | air | asphere |
| 11 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.30709 | -2.14E-02 | 5.25E-03 | -3.13E-02 | 1.53E-02 | 1.19E-03 | -5.54E-03 | -2.67E-13 |
| 2 | -1 | -7.27E-02 | 1.31E-01 | -9.62E-02 | -3.59E-01 | 6.48E-01 | -3.15E-01 | -1.2E-09 |
| 3 | 99 | -1.86E-02 | 3.52E-01 | -9.58E-01 | 1.83E+00 | -2.85E+00 | 2.83E+00 | -1.19E+00 |
| 4 | 23.57458 | -4.02E-03 | 1.61E-02 | 1.87E-01 | -9.38E-01 | 1.2E+00 | -5.63E-01 | 0 |
| 5 | 79.34745 | -1.04E-01 | 1.58E-01 | -1.1E+00 | 3.74E+00 | -7.14E+00 | 6.8E+00 | -2.48E+00 |
| 6 | 23.76189 | -8.28E-02 | -9.3E-03 | 1.3E-01 | -4.05E-01 | 6.62E-01 | -5.39E-01 | 1.85E-01 |
| 7 | -53.9959 | 3.76E-02 | -7.54E-02 | 5.8E-02 | -9.86E-02 | 8.39E-02 | -3.43E-02 | 4.8E-03 |
| 8 | -33.92257 | -5.68E-02 | 1.34E-01 | -1.74E-01 | 1.08E-01 | -3.75E-02 | 6.87E-03 | -5.18E-04 |
| 9 | -12.34681 | -2.46E-01 | 1.34E-01 | -7.03E-02 | 3.07E-02 | -7.83E-03 | 1.02E-03 | -5.31E-05 |
| 10 | -6.97022 | -8.29E-02 | 1.79E-02 | -1.23E-03 | -1.43E-03 | 4.99E-04 | -6.76E-05 | 3.62E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.49 deg | 3.08 | mm | 0.0616 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.74743): the printed height may be that of the image sensor,
  or a rounded field angle.
