# Miniature camera lens, 4 elements, 3 mm, f/2.5

- lens: US8773771B2/example-2
- source: US8773771B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.5
- half_field_deg: 37.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3 mm at f/2.5, with a half field of 37.56 degrees.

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
- Half field: 37.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 2.235 | 0.78 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.459 | 0.05 | air | asphere |
| 4 | -3.359 | 0.39 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.059 | 0.44 | air | asphere |
| 6 | -3.759 | 0.73 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.621 | 0.11 | air | asphere |
| 8 | -7.312 | 0.4 | 1.53368 / 55.9 | element 4 |
| 9 | 0.798 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.57 | -8.07021E-02 | -3.78734E-02 | -2.29717E-01 | 1.00622E-01 | -2.48014E-02 | 0 | 0 |
| 3 | -11.18 | -3.61943E-01 | 3.52348E-01 | -2.20672E-01 | -2.72644E-02 | -3.43088E-02 | 0 | 0 |
| 4 | -64.296 | -2.52382E-01 | 1.58717E-01 | 2.07503E-01 | -1.53876E-01 | 2.7869E-02 | 0 | 0 |
| 5 | -11.706 | 5.64289E-02 | -7.37461E-02 | 3.8701E-02 | 2.38988E-02 | -1.21438E-02 | 0 | 0 |
| 6 | -3.551 | -1.33343E-01 | 3.45618E-01 | -2.82505E-01 | 6.91217E-02 | 2.13277E-03 | 1.67222E-03 | -7.8008E-03 |
| 7 | -3.323 | -2.96325E-01 | 3.33203E-01 | -1.07909E-01 | 1.30004E-02 | 6.14409E-04 | 7.86108E-05 | 2.21878E-04 |
| 9 | -7.525 | -7.96931E-02 | 2.18417E-02 | -4.97927E-03 | 4.07108E-04 | -5.81818E-06 | -7.35653E-07 | -1.24411E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.56 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
