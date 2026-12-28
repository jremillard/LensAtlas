# Miniature camera lens, 4 elements, 1.6 mm, f/2.2

- lens: US8941933B2/embodiment-8
- source: US8941933B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 2.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.6 mm at f/2.2, with a half field of
36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 0.748 | 0.398 | 1.544 / 55.9 | element 1, asphere |
| 3 | 23.375 | 0.174 | air | asphere |
| 4 | -1.126 | 0.194 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.87 | 0.029 | air | asphere |
| 6 | 1.771 | 0.287 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.942 | 0.025 | air | asphere |
| 8 | 0.804 | 0.315 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.513 | 0.3 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.27644 | -1.9916E-01 | -1.36E+00 | 4.0426E+00 | -1.1494E+02 | 8.0418E+02 | -3.3228E+03 | 0 |
| 3 | 10 | -1.2633E+00 | -1.5653E+00 | -5.3817E+00 | -3.8963E+02 | 3.2924E+03 | -7.9165E+03 | 0 |
| 4 | -20 | -7.4225E+00 | 6.8835E+01 | -7.8533E+02 | 5.5272E+03 | -1.7681E+04 | 1.9698E+04 | 0 |
| 5 | -16.522 | -5.0219E+00 | 1.7226E+01 | -5.9324E+01 | 2.5872E+02 | -2.3396E+02 | -1.0223E+01 | 0 |
| 6 | -20 | 1.5749E+00 | -5.1558E+01 | 5.9216E+02 | -4.066E+03 | 1.6628E+04 | -3.7536E+04 | 3.5644E+04 |
| 7 | -1.6122 | -6.7679E-01 | 1.5181E+01 | -5.5771E+01 | 9.3321E+01 | -8.0322E+01 | 3.7593E+01 | -1.58E+01 |
| 8 | -5.8802 | -4.7107E+00 | 1.7231E+01 | -3.716E+01 | 7.1016E+01 | -1.1636E+02 | 1.1734E+02 | -4.9898E+01 |
| 9 | -3.6843 | -2.4236E+00 | 8.1334E+00 | -2.055E+01 | 3.5607E+01 | -4.0262E+01 | 2.6392E+01 | -7.4548E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.07 | mm | 0.00856 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
