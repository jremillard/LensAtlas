# Miniature camera lens, 3 elements, 0.84 mm, f/2.2

- lens: US9897779B2/table-3
- source: US9897779B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.84
- f_number: 2.2
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by APPLE INC. from the patent "Camera lens system with three lens
components". It has 3 elements and 5 aspheric surfaces. The focal length is 0.84 mm at f/2.2, with a
half field of 36.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | 1.5445 / 56.98 | element 1 |
| 2 | -1.23373 | 0.246148 | air | asphere |
| 3 | -0.97389 | 0.276354 | 1.5445 / 56.98 | element 2, asphere |
| 4 | -0.50253 | 0.08 | air | asphere |
| 5 | 0.36652 | 0.172973 | 1.6425 / 22.47 | element 3, asphere |
| 6 | 0.31306 | 0.286431 | air | asphere |
| 7 | infinity | 0.11 | 1.517 / 64.2 |  |
| 8 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.332565 | 7.36945E-02 | 1.19965E+02 | -2.80797E+03 | 1.18365E+04 | 6.49255E+05 | -7.19958E+06 |
| 3 | 1.070518 | 1.94109E+00 | 1.33024E+01 | -2.6218E+02 | 2.00454E+03 | -4.8381E+03 | 0 |
| 4 | 0.18741 | -2.3662E+00 | 3.12577E+01 | -5.39436E+01 | -8.07817E+02 | 4.3204E+03 | 0 |
| 5 | -3.872297 | 9.16459E-01 | -1.63479E+01 | 1.94595E+01 | 2.77371E+01 | -1.70967E+02 | 0 |
| 6 | -1.01455 | -4.01908E+00 | -8.5664E-01 | 2.64468E+01 | -6.30522E+01 | 4.95775E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8397 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
