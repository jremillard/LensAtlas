# Camera lens, 6 elements, 1 mm, f/2.2

- lens: US8508855B2/table-7
- source: US8508855B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Projection lens and projection-type display
apparatus using the lens". It has 6 elements and 4 aspheric surfaces. The focal length is 1 mm at
f/2.2, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 71.968 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.395 | 0.086 | 1.5101 / 56.2 | element 1, asphere |
| 2 | 0.692 | 0.061 | air | asphere |
| 3 | 0.719 | 0.215 | 1.7725 / 49.6 | element 2 |
| 4 | -1.586 | 0.014 | air |  |
| 5 | 0.393 | 0.235 | 1.6935 / 53.2 | element 3, asphere |
| 6 | 1.255 | 0.097 | air | asphere |
| 7 | -1.02 | 0.054 | 1.8467 / 23.8 | element 4 |
| 8 | 0.704 | 0.046 | air |  |
| 9 | 3.212 | 0.158 | 1.713 / 53.9 | element 5 |
| 10 | -0.751 | 0.108 | air |  |
| 11 | infinity | 0.806 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.072 | air |  |
| 13 | 1.176 | 0.18 | 1.8061 / 40.9 | element 6 |
| 14 | infinity | 0.062 | air |  |
| 15 | infinity | 0.108 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.004043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.06983E+00 | 1.62605E+01 | -7.52623E+01 | 1.582E+02 | 9.38801E+01 | -1.57833E+03 | 3.12054E+03 |
| 2 | 0 | -3.96289E+00 | 1.39482E+01 | 1.30803E+01 | -6.85039E+01 | -8.43208E+01 | -2.99084E+01 | 8.15941E+02 |
| 5 | 0 | -2.411E+00 | 0 | 2.57974E+00 | 0 | 5.16956E+01 | 0 | -6.40602E+02 |
| 6 | 0 | 2.23771E+00 | 0 | 2.21007E+00 | 0 | 1.24166E+02 | 0 | 5.80033E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
