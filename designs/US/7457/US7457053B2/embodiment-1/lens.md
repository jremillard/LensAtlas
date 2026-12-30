# Camera lens, 4 elements, 2.073 mm

- lens: US7457053B2/embodiment-1
- source: US7457053B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.073
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging optical
system". It has 4 elements and 4 aspheric surfaces. The focal length is 2.073 mm, with a half field
of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1736 | air | stop |
| 2 | 0.8962 | 0.25 | 1.4431 / 49 | element 1, asphere |
| 3 | infinity | 0.65 | 1.474 / 65.4 |  |
| 4 | infinity | 0.13 | 1.4821 / 51.3 | element 2 |
| 5 | 1.5091 | 0.2382 | air | asphere |
| 6 | 0.7668 | 0.13 | 1.4431 / 49 | element 3, asphere |
| 7 | infinity | 0.4 | 1.474 / 65.4 |  |
| 8 | infinity | 0.12 | 1.4431 / 49 | element 4 |
| 9 | 0.9645 | 0.6426 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.387253 | -2.0637E-01 | 4.2681E-01 | -1.4012E+00 |
| 5 | -60.6302 | 9.2441E-02 | -1.5807E-01 | 1.712092E+00 |
| 6 | -11.5394 | -1.0171E-01 | -1.27403E+00 | 8.41102E-01 |
| 9 | -7.06865 | -1.0144E-01 | -2.5405E-01 | 8.5971E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.073 | mm | 0.00829 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
