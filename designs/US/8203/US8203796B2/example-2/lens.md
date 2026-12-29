# Miniature camera lens, 5 elements, 4.28 mm

- lens: US8203796B2/example-2
- source: US8203796B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.28 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.562 | 0.62 | 1.54454 / 55.93 | element 1, asphere |
| 3 | -5.723 | 0.04 | air | asphere |
| 4 | 5.33 | 0.33 | 1.63494 / 23.91 | element 2, asphere |
| 5 | 1.462 | 0.29 | air | asphere |
| 6 | -41.633 | 0.34 | 1.60352 / 28.21 | element 3, asphere |
| 7 | -6.459 | 0.51 | air | asphere |
| 8 | -2.971 | 0.33 | 1.60352 / 28.21 | element 4, asphere |
| 9 | -1.697 | 0.58 | air | asphere |
| 10 | -1.453 | 0.81 | 1.54454 / 55.93 | element 5, asphere |
| 11 | -7.483 | 0.25 | air | asphere |
| 12 | infinity | 0.2 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.251 | -6.57688E-03 | -1.08256E-02 | -2.88799E-02 | -5.91158E-03 |
| 3 | 5.554 | 6.34805E-02 | -1.12391E-01 | 1.01639E-01 | -5.33485E-02 |
| 4 | -171.109 | 5.52591E-02 | -5.59237E-02 | 1.30568E-01 | -5.13041E-02 |
| 5 | -0.238 | -1.73099E-01 | 2.88831E-01 | -2.17465E-01 | 1.23197E-01 |
| 6 | 43.598 | -8.87746E-02 | -7.59662E-02 | 2.87338E-01 | -1.19189E-01 |
| 7 | 25.501 | -5.60907E-02 | -6.79959E-02 | 1.24828E-01 | 3.11344E-02 |
| 8 | 0.363 | -4.35137E-02 | -4.64459E-02 | -8.27315E-03 | 1.12264E-03 |
| 9 | 0.173 | 6.74807E-02 | 1.99499E-02 | -6.40927E-03 | 1.56685E-03 |
| 10 | -1.578 | 5.99798E-02 | -8.31077E-03 | 7.03202E-04 | -5.05168E-05 |
| 11 | -200 | -2.41208E-02 | -7.90557E-04 | -3.92103E-04 | 4.61755E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the text prints this F-number.
