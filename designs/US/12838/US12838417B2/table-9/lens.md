# Wide-angle lens, 6 elements, 2.3 mm, f/2

- lens: US12838417B2/table-9
- source: US12838417B2
- example: Table 9, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Young Optics Inc. from the patent "Low thermal-drift optical lens". It has 6
elements and 4 aspheric surfaces. The focal length is 2.3 mm at f/2, with a half field of 91
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.343 | 0.567 | 1.697 / 55.46 | element 1 |
| 2 | 1.8 | 1.225 | air |  |
| 3 | -5.095 | 0.629 | 1.667 / 20.36 | element 2, asphere |
| 4 | -16.447 | 0.355 | air | asphere |
| 5 | infinity | 0.073 | air | stop |
| 6 | -19.786 | 2.238 | 1.618 / 63.396 | element 3 |
| 7 | -2.64 | 0.572 | air |  |
| 8 | -7.276 | 1.574 | 1.533 / 55.75 | element 4, asphere |
| 9 | -2.96 | 0.05 | air | asphere |
| 10 | 4.785 | 2.685 | 1.55 / 75.496 | element 5 |
| 11 | -4.785 | 0.5 | 2.104 / 17.018 | element 6 |
| 12 | infinity | 1.873 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.046 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.167 |  |
| 16 | infinity | 0.004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.85E-02 | -6.97E-03 | 1.48E-03 | -1.52E-04 |
| 4 | 0 | 6.49E-02 | -1.52E-02 | 1.17E-02 | 0 |
| 8 | 0 | -1.65E-03 | 3.46E-04 | -3.91E-05 | 7.59E-06 |
| 9 | -4.19513 | -1.78E-02 | 2.16E-03 | -2.76E-04 | 1.78E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
