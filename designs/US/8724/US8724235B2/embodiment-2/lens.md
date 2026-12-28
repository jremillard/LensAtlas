# Miniature camera lens, 3 elements, 1.69 mm, f/2.45

- lens: US8724235B2/embodiment-2
- source: US8724235B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.69
- f_number: 2.45
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.69 mm at f/2.45, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69889 | 0.436 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.22041 | -0.048 | air | asphere |
| 3 | infinity | 0.36 | air | stop |
| 4 | -0.34473 | 0.287 | 1.632 / 23.4 | element 2, asphere |
| 5 | -0.45792 | 0.035 | air | asphere |
| 6 | 1.59676 | 0.44 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.35875 | 0.25 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -22.8108 | 1.81729E-01 | -5.75066E+00 | 2.27095E+01 | -7.76092E+01 | 0 |
| 2 | 0 | -9.06E-01 | 2.38381E+00 | -2.78202E+01 | 1.03098E+02 | 0 |
| 4 | -2.19809 | -2.92888E+00 | 3.20397E+01 | -1.014E+02 | 1.17552E+02 | 0 |
| 5 | -1.82183 | -1.63112E-02 | 5.2204E+00 | -3.38412E-01 | -1.2955E+01 | 0 |
| 6 | -9.92196 | 2.37878E-02 | -2.4351E-02 | -1.51644E-02 | 0 | 0 |
| 7 | -29.4521 | -3.16388E-01 | 6.5853E-01 | -8.15018E-01 | 4.73235E-01 | -1.18004E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.00676 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -121.94 | mm | 0.976 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -48.06 | mm | 0.384 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
