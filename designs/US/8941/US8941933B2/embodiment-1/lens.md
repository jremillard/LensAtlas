# Miniature camera lens, 4 elements, 1.48 mm, f/2.43

- lens: US8941933B2/embodiment-1
- source: US8941933B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2.43
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.48 mm at f/2.43, with a half field of
34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 0.6 | 0.291 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.711 | 0.166 | air | asphere |
| 4 | -1.141 | 0.19 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.379 | 0.059 | air | asphere |
| 6 | 4.46 | 0.238 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.686 | 0.025 | air | asphere |
| 8 | 0.9 | 0.233 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.409 | 0.25 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.35292 | -3.9441E-01 | -2.1419E+00 | 4.7866E+01 | -4.6317E+02 | 0 | 0 | 0 |
| 3 | 90 | -6.3144E-01 | -2.2005E+01 | 2.789E+02 | -1.8152E+03 | 0 | 0 | 0 |
| 4 | -90 | -1.2954E+01 | 2.0875E+02 | -2.7381E+03 | 2.1369E+04 | -7.1807E+04 | 0 | 0 |
| 5 | -56.836 | -5.9047E+00 | 3.4038E+01 | -1.7832E+02 | 1.0565E+03 | -2.0692E+03 | 0 | 0 |
| 6 | -90 | 3.1493E+00 | -9.7888E+01 | 1.5476E+03 | -1.5843E+04 | 9.4902E+04 | -3.0495E+05 | 4.032E+05 |
| 7 | -9.9597 | -4.0292E-02 | 2.6866E+01 | -1.8256E+02 | 4.9556E+02 | -6.3994E+02 | 3.6853E+02 | -7.5129E+01 |
| 8 | -1.2072 | -6.6E+00 | 3.3649E+01 | -7.3181E+01 | 1.7092E+01 | 1.6451E+02 | -1.9572E+02 | 4.1705E+01 |
| 9 | -5.4963 | -3.1616E+00 | 1.3851E+01 | -4.5086E+01 | 1.0343E+02 | -1.5459E+02 | 1.2742E+02 | -4.2197E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
