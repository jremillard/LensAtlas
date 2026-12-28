# Miniature camera lens, 4 elements, 3.7 mm, f/2.8

- lens: US8289629B2/example-4
- source: US8289629B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system". It has 4
elements and 7 aspheric surfaces. The focal length is 3.7 mm at f/2.8, with a half field of 37
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7289 | 0.88 | 1.5283 / 56.45 | element 1, asphere |
| 2 | -3.3387 | 0.1 | 1.6402 / 23.38 | element 2, asphere |
| 3 | 10.9103 | 0.1 | air | asphere |
| 4 | infinity | 0.14 | air | stop |
| 5 | -4.5087 | 1.38 | 1.5886 / 30.21 | element 3, asphere |
| 6 | -1.1318 | 0.67 | air | asphere |
| 7 | -1.1891 | 0.38 | 1.6412 / 23.9 | element 4, asphere |
| 8 | 10.2398 | 0.3 | air | asphere |
| 9 | infinity | 0.55 | 1.5183 / 64.14 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1608 | 2.7771E-02 | 1.1015E-02 | 2.6909E-03 | 0 |
| 2 | -18.3926 | -7.7303E-02 | 0 | -9.1173E-03 | 0 |
| 3 | 54.3775 | -8.2947E-03 | -5.1992E-02 | -1.207E-02 | 0 |
| 5 | 14.6735 | -9.4106E-02 | -4.5784E-02 | -1.5287E-01 | 0 |
| 6 | -2.2985 | -8.9822E-02 | 1.0786E-04 | -7.1706E-03 | 0 |
| 7 | -3.3189 | -9.1252E-02 | -1.2137E-03 | 2.7849E-04 | 0 |
| 8 | 19.5857 | -3.8961E-02 | 6.1177E-03 | -6.3729E-04 | 4.8526E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
