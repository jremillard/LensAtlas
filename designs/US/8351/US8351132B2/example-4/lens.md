# Miniature camera lens, 5 elements

- lens: US8351132B2/example-4
- source: US8351132B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 5.434 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air |  |
| 2 | 2.315 | 1.2 | 1.53367 / 60.87 | element 1, asphere |
| 3 | -6.27 | 0.08 | air | asphere |
| 4 | -58.293 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 3.746 | 0.81 | air | asphere |
| 6 | -4.73 | 0.61 | 1.617 / 27.2 | element 3, asphere |
| 7 | -5.093 | 0.66 | 1.524 / 50.4 | element 4, asphere |
| 8 | -1.596 | 0.67 | air | asphere |
| 9 | -4.354 | 0.5 | 1.53367 / 55.87 | element 5, asphere |
| 10 | 2.797 | 0.82 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.905 | 1.32337E-03 | -5.57899E-04 | -1.43473E-03 | -2.22137E-03 | -1.62478E-04 | 0 |
| 3 | 1.862 | -1.09219E-02 | -8.04554E-03 | -2.35317E-03 | -1.18504E-03 | -1.62478E-04 | 0 |
| 4 | 0.002 | -3.66422E-03 | -2.0123E-03 | -5.31835E-04 | 4.79498E-04 | -1.62478E-04 | 0 |
| 5 | 4.335 | 2.70899E-03 | -1.13574E-03 | -4.9026E-04 | 1.80836E-03 | -1.62478E-04 | -1.59351E-08 |
| 6 | 10.316 | -7.27178E-03 | -3.91332E-04 | 1.54472E-03 | -1.16789E-03 | 0 | 0 |
| 7 | -0.141 | 1.42977E-03 | -2.7727E-03 | -6.35765E-04 | 3.1147E-05 | 0 | 0 |
| 8 | -2.148 | -2.89521E-04 | -7.32016E-03 | 2.30191E-03 | -2.2467E-04 | 0 | 0 |
| 9 | -12.054 | -7.1269E-03 | -3.53107E-04 | 3.55327E-04 | -2.23638E-05 | 0 | 0 |
| 10 | -12.054 | -2.27895E-02 | 2.94208E-03 | -4.26294E-04 | 2.18443E-05 | -9.57743E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.34 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.434 mm follows from the table.
