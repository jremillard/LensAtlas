# Miniature camera lens, 4 elements, 1.54 mm, f/2.22

- lens: US8976464B2/example-7
- source: US8976464B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.22
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 1.54 mm at f/2.22, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop in the patent, stop |
| 2 | 1.387 | 0.407 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -1.203 | 0.131 | air | 2 in the patent, asphere |
| 4 | -0.877 | 0.203 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 200 | 0.09 | air | 4 in the patent, asphere |
| 6 | -1.364 | 0.351 | 1.5438 / 55.57 | 5 in the patent, element 3, asphere |
| 7 | -0.484 | 0.023 | air | 6 in the patent, asphere |
| 8 | 0.955 | 0.325 | 1.5438 / 55.57 | 7 in the patent, element 4, asphere |
| 9 | 0.465 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.245 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.262E-01 | -8.6E+00 | 4.918E+01 | -2.104E+02 | -2.629E+02 | 0 | 0 |
| 3 | 0 | -1.959E+00 | -8.374E-02 | 1.161E+01 | -4.898E+01 | 0 | 0 | 0 |
| 4 | 0 | -4.535E+00 | 1.501E+01 | 3.159E+01 | -1.953E+02 | 2.779E+02 | 0 | 0 |
| 5 | 0 | -1.219E+00 | -1.472E+00 | 2.275E+01 | -5.917E+01 | 4.425E+01 | 0 | 0 |
| 6 | 0 | 2.988E+00 | -1.407E+01 | 2.802E+01 | -6.535E+00 | -4.541E+01 | 0 | 0 |
| 7 | -3.319 | -2.657E-01 | 5.42E+00 | -2.116E+01 | 3.455E+01 | 3.289E+01 | -1.723E+02 | 1.508E+02 |
| 8 | 0 | -1.118E+00 | -1.716E-01 | 2.545E+00 | -3.32E+00 | -1.236E+00 | 5.651E+00 | -3.487E+00 |
| 9 | -4.643 | -5.533E-01 | 8.722E-01 | -1.345E+00 | 1.532E+00 | -1.215E+00 | 5.699E-01 | -1.171E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 1.29 | mm | 0.0258 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
