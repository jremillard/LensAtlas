# Miniature camera lens, 7 elements, 6.58 mm, f/2.7

- lens: US9541730B2/example-4
- source: US9541730B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.58
- f_number: 2.7
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.58 mm at f/2.7, with a half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.094 | 0.709 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 18.265 | 0.091 | air | asphere |
| 3 | 149.869 | 0.286 | 1.6355 / 24 | element 2, asphere |
| 4 | 8.321 | 0.332 | air | asphere |
| 5 | -44.743 | 0.474 | 1.6355 / 24 | element 3, asphere |
| 6 | 631.923 | 1.233 | air | asphere |
| 7 | -12.494 | 0.352 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.802 | 0.037 | air | asphere |
| 9 | 20.999 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 8.539 | 0.294 | air | asphere |
| 11 | 12.428 | 0.58 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 8.742 | 0.303 | air | asphere |
| 13 | 22.998 | 0.523 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.749 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.892E-04 | -1.001E-03 | -1.142E-03 | -1.165E-03 | 6.915E-04 | -2.917E-04 | -2.805E-04 |
| 2 | 0 | -7.015E-02 | 3.117E-02 | -4.145E-04 | -3.478E-03 | -1.637E-03 | -1.442E-04 | 3.801E-04 |
| 3 | 0 | -7.109E-02 | 6.425E-02 | -7.337E-03 | -4.771E-03 | -7.589E-04 | 6.636E-04 | 3.497E-04 |
| 4 | 0 | -1.703E-02 | 4.106E-02 | -5.205E-03 | -2.994E-03 | 1.503E-03 | 5.453E-04 | 1.614E-04 |
| 5 | 0 | -4.694E-02 | 4.353E-03 | 6.064E-04 | 1.506E-03 | 5.856E-04 | 1.643E-04 | 1.317E-04 |
| 6 | 0 | -3.486E-02 | 1.909E-03 | 2.397E-03 | 2.932E-04 | -1.362E-05 | 1.947E-04 | -3.844E-05 |
| 7 | 0 | -1.544E-02 | -1.15E-02 | 7.726E-03 | -3.196E-04 | -3.36E-03 | 1.78E-03 | -2.839E-04 |
| 8 | 0 | -9.514E-03 | 8.817E-03 | -1.361E-03 | -3.56E-03 | 2.668E-03 | -6.826E-04 | 6.002E-05 |
| 9 | 0 | -1.786E-02 | 6.056E-03 | -4.587E-03 | -2.595E-04 | 8.166E-04 | -2.182E-04 | 1.859E-05 |
| 10 | 0 | -1.829E-02 | -1.818E-03 | -9.221E-05 | 9.675E-06 | 1.59E-05 | 2.459E-06 | -5.978E-07 |
| 11 | 0 | -3.668E-02 | 1.601E-03 | 1.713E-04 | 1.451E-05 | 1.972E-06 | 2.845E-07 | -1.146E-07 |
| 12 | 0 | -7.337E-03 | -8.988E-04 | 7.228E-05 | 2.606E-07 | -1.753E-06 | -1.417E-07 | 2.78E-08 |
| 13 | 0 | -3.009E-02 | 8.104E-03 | -1.311E-03 | 1.031E-04 | -1.212E-05 | 1.653E-06 | -7.866E-08 |
| 14 | 0 | -5.724E-02 | 9.863E-03 | -1.759E-03 | 2.354E-04 | -2.034E-05 | 9.676E-07 | -1.898E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.58 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
