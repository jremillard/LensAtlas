# Miniature camera lens, 4 elements, 3.57 mm, f/2.7

- lens: US8773771B2/example-6
- source: US8773771B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.7
- half_field_deg: 38.86
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3.57 mm at f/2.7, with a half field of 38.86 degrees.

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
- Half field: 38.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 2.752 | 0.95 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.808 | 0.06 | air | asphere |
| 4 | -4.208 | 0.51 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.559 | 0.55 | air | asphere |
| 6 | -5.127 | 0.89 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.78 | 0.14 | air | asphere |
| 8 | -10.103 | 0.52 | 1.53368 / 55.9 | element 4 |
| 9 | 0.979 | 0.85 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.505 | -4.16755E-02 | -1.42717E-02 | -5.03376E-02 | 1.22474E-02 | -6.52524E-04 | 0 | 0 |
| 3 | -11.096 | -1.85216E-01 | 1.16308E-01 | -4.70315E-02 | -7.85153E-03 | -8.65167E-03 | 0 | 0 |
| 4 | -65.155 | -1.29531E-01 | 5.12818E-02 | 4.4438E-02 | -1.66526E-02 | -1.77233E-04 | 0 | 0 |
| 5 | -11.722 | 2.88106E-02 | -2.41356E-02 | 8.13664E-03 | 3.281E-03 | -8.76236E-04 | 0 | 0 |
| 6 | -2.733 | -6.89399E-02 | 1.12794E-01 | -5.92483E-02 | 9.29311E-03 | 1.72055E-04 | 7.04992E-05 | -2.95654E-04 |
| 7 | -3.238 | -1.51732E-01 | 1.09416E-01 | -2.25464E-02 | 1.76828E-03 | 6.25721E-05 | 9.00277E-06 | 1.01901E-05 |
| 9 | -6.828 | -3.78831E-02 | 6.92859E-03 | -1.10287E-03 | 5.32732E-05 | -4.40645E-07 | -1.51789E-08 | -3.81205E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.86 deg | 2.864 | mm | 0.0573 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
