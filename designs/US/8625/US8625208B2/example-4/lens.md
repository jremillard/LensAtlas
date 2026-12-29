# Miniature camera lens, 5 elements, 3.85 mm

- lens: US8625208B2/example-4
- source: US8625208B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.85 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.554 | 0.7 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -12.927 | 0.02 | air | asphere |
| 4 | 8.964 | 0.34 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 1.816 | 0.49 | air | asphere |
| 6 | -50.568 | 0.55 | 1.54455 / 55.96 | element 3, asphere |
| 7 | -5.071 | 0.25 | air | asphere |
| 8 | -4.044 | 0.56 | 1.54455 / 55.96 | element 4, asphere |
| 9 | -1.167 | 0.52 | air | asphere |
| 10 | -1.032 | 0.3 | 1.53368 / 55.9 | element 5, asphere |
| 11 | -10.746 | 0.31 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.25 | 7.95342E-03 | -1.27528E-02 | 3.00281E-02 | 0 | 0 | 0 |
| 3 | -464.767 | 6.2193E-02 | -4.63585E-02 | 7.77212E-02 | 0 | 0 | 0 |
| 4 | -175.971 | 2.16665E-02 | -8.82342E-02 | 9.43827E-02 | -4.27755E-02 | 0 | 0 |
| 5 | 1.389 | -7.83921E-02 | 4.1689E-02 | -5.26214E-02 | 2.33161E-02 | 0 | 0 |
| 6 | 0 | -2.12686E-02 | -2.93123E-02 | 4.07694E-02 | -8.3804E-03 | 0 | 0 |
| 7 | -3.923 | 1.23522E-02 | -5.707E-02 | -1.53639E-02 | 1.8199E-02 | 0 | 0 |
| 8 | 1.427 | -6.01029E-02 | 9.64419E-02 | -1.06614E-01 | 3.50262E-02 | -2.29025E-03 | 0 |
| 9 | -0.577 | 1.85483E-02 | 7.12409E-02 | -1.79445E-02 | 2.27696E-03 | 8.09449E-05 | 0 |
| 10 | -1.661 | 4.64844E-02 | -8.2899E-03 | 8.56243E-04 | 1.35252E-04 | -1.62567E-05 | -3.36708E-06 |
| 11 | -2709.502 | -2.62873E-02 | 2.01195E-03 | -8.80401E-04 | 2.69088E-05 | 9.46183E-06 | -1.6905E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
