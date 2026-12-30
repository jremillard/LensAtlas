# Camera lens, 2 elements, 4.454 mm, f/4

- lens: US7035023B2/example-19
- source: US7035023B2
- example: Example 19, in text.md
- type: camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.454
- f_number: 4
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 4.454 mm at f/4, with a half field of 28.8 degrees.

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
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 28.4 | 1.3 | 1.772499 / 49.6 | element 1, asphere |
| 3 | -1.348 | 0.39 | air | asphere |
| 4 | -0.848 | 0.9 | 1.8331 / 24.1 | element 2, asphere |
| 5 | -1.84 | 2.41 | air | asphere |
| 6 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 7 | infinity | 0.2 | air |  |
| 8 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.564623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 836.502 | -5.95348E-02 | -2.47814E-01 | 5.35262E-01 | -6.50223E-01 |
| 3 | -6.08034 | -2.77113E-01 | 2.21125E-01 | -1.45743E-01 | 2.45699E-02 |
| 4 | -1.83361 | -1.21105E-02 | 1.18096E-01 | -4.77536E-02 | -2.67989E-02 |
| 5 | -1.84053 | 4.88988E-02 | 1.15709E-02 | 5.92701E-03 | -5.2473E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.454 | mm | 0.0178 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
