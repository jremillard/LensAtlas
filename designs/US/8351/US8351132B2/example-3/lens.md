# Miniature camera lens, 5 elements

- lens: US8351132B2/example-3
- source: US8351132B2
- example: Example 3, in text.md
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
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 4.329 mm.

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
| 1 | infinity | -0.25 | air |  |
| 2 | 1.776 | 1 | 1.53367 / 55.87 | element 1, asphere |
| 3 | -11.786 | 0.06 | air | asphere |
| 4 | 16.683 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 2.628 | 0.72 | air | asphere |
| 6 | -4.883 | 0.27 | 1.617 / 27.2 | element 3, asphere |
| 7 | -19.594 | 0.54 | 1.524 / 50.4 | element 4, asphere |
| 8 | -1.038 | 0.17 | air | asphere |
| 9 | -7.442 | 0.51 | 1.53367 / 55.87 | element 5, asphere |
| 10 | 1.387 | 0.6 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.657 | 7.83905E-03 | -7.70433E-03 | 1.71064E-02 | -1.65701E-02 | -5.18466E-03 | 0 |
| 3 | 0.082 | -3.75783E-02 | -2.83307E-02 | 2.93728E-03 | -2.60012E-04 | -5.18466E-03 | 0 |
| 4 | 0.649 | -5.07674E-02 | -2.78035E-02 | 6.14931E-03 | 1.22851E-02 | -5.18466E-03 | -1E-06 |
| 5 | 0.951 | 5.68456E-04 | 6.36465E-03 | -2.49656E-02 | 3.55404E-02 | -5.18466E-03 | 0 |
| 6 | 14.872 | 2.01314E-03 | 3.35717E-03 | 2.08534E-03 | -1.7682E-03 | 0 | 0 |
| 7 | 0.182 | -4.89104E-02 | -3.35508E-02 | 1.45463E-02 | -3.93443E-03 | 0 | 0 |
| 8 | -3.632 | -2.82201E-02 | 6.72065E-04 | 1.37424E-02 | -3.93443E-03 | 0 | 0 |
| 9 | -10.231 | -3.52124E-02 | -2.12477E-03 | 4.16451E-03 | -5.21474E-04 | 0 | 0 |
| 10 | -10.231 | -5.78997E-02 | 1.40719E-02 | -3.32962E-03 | 2.85041E-04 | 1E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.53 | mm | 0.087 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.329 mm follows from the table.
