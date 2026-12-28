# Miniature camera lens, 4 elements, 1.31 mm, f/2.7

- lens: US8441745B2/embodiment-5
- source: US8441745B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 2.7
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly for
image taking". It has 4 elements and 8 aspheric surfaces. The focal length is 1.31 mm at f/2.7, with
a half field of 44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6529 | 0.644 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.258 | 0.367 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | -0.93513 | 0.365 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.98513 | 0.035 | air | asphere |
| 6 | 1.21456 | 0.787 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.52064 | 0.176 | air | asphere |
| 8 | -0.3178 | 0.276 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.66379 | 0.4 | air | asphere |
| 10 | infinity | 0.4 | 1.516 / 64.1 |  |
| 11 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.4029E-01 | -2.67343E-01 | 1.76741E-01 | -4.85097E-02 | 0 | 0 |
| 2 | -36.7935 | 9.61744E-01 | -1.618E+00 | 4.1807E+00 | -6.61421E+00 | 0 | 0 |
| 4 | 2.7898 | 2.0382E-02 | -3.91866E+00 | 6.74814E+01 | -5.82105E+02 | 5.17264E-06 | 2.10649E-06 |
| 5 | 1.83351 | -1.68158E+00 | 1.35945E+01 | -5.04388E+01 | 5.96977E+01 | 2.04408E-06 | 2.10756E-06 |
| 6 | -39.5469 | 4.92033E-01 | -5.66676E-01 | 8.23936E-01 | -2.48604E-01 | 0 | 0 |
| 7 | -3.18456 | -7.80398E-01 | 1.6281E+00 | -5.90968E-01 | 9.34098E-01 | 0 | 0 |
| 8 | -2.03504 | 6.1285E-01 | -8.22225E-01 | 1.10562E+00 | -7.29867E-01 | 0 | 0 |
| 9 | -2.57273 | 1.11177E+00 | -1.22492E+00 | 7.40234E-01 | -2.51425E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.53 | mm | 0.172 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
