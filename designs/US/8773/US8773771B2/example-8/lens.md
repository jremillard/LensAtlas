# Miniature camera lens, 4 elements, 3 mm, f/2.7

- lens: US8773771B2/example-8
- source: US8773771B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.7
- half_field_deg: 37.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3 mm at f/2.7, with a half field of 37.48 degrees.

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
- Half field: 37.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 2.229 | 0.64 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.48 | 0.05 | air | asphere |
| 4 | -3.79 | 0.44 | 1.61421 / 25.6 | element 2, asphere |
| 5 | 2.165 | 0.44 | air | asphere |
| 6 | -3.256 | 0.81 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.614 | 0.11 | air | asphere |
| 8 | -8.994 | 0.4 | 1.53368 / 55.9 | element 4 |
| 9 | 0.772 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.752 | -9.23846E-02 | -6.51163E-02 | -2.62825E-01 | 7.21874E-02 | -8.47073E-03 | 0 | 0 |
| 3 | -11.875 | -3.55736E-01 | 3.54209E-01 | -2.32499E-01 | -2.17661E-02 | 1.34921E-01 | 0 | 0 |
| 4 | -105.486 | -2.26646E-01 | 2.21163E-01 | 3.13503E-01 | -7.90071E-02 | -1.60029E-01 | 0 | 0 |
| 5 | -15.234 | 4.91755E-02 | -7.37328E-02 | 4.87899E-02 | 4.03077E-02 | -2.45237E-02 | 0 | 0 |
| 6 | 1.209 | -1.47938E-01 | 3.52452E-01 | -2.82518E-01 | 6.19811E-02 | -8.37973E-03 | -1.01549E-02 | -2.01662E-02 |
| 7 | -3.241 | -2.88986E-01 | 3.34359E-01 | -1.0787E-01 | 1.32379E-02 | 9.38235E-04 | 3.51121E-04 | 4.1595E-04 |
| 9 | -6.93 | -8.4653E-02 | 2.09949E-02 | -4.85174E-03 | 4.52464E-04 | -1.57481E-06 | -1.59823E-06 | -1.86998E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.48 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
