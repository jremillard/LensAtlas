# Miniature camera lens, 5 elements

- lens: US8351132B2/example-1
- source: US8351132B2
- example: Example 1, in text.md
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
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 4.192 mm.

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
| 1 | infinity | -0.24 | air |  |
| 2 | 1.856 | 1.08 | 1.53367 / 55.87 | element 1, asphere |
| 3 | -5.955 | 0.05 | air | asphere |
| 4 | -14338.301 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 2.873 | 0.63 | air | asphere |
| 6 | -4.131 | 0.39 | 1.617 / 27.2 | element 3, asphere |
| 7 | -5.364 | 0.53 | 1.524 / 50.4 | element 4, asphere |
| 8 | -1.124 | 0.31 | air | asphere |
| 9 | -6.298 | 0.5 | 1.53367 / 55.87 | element 5, asphere |
| 10 | 1.575 | 0.6 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.608 | 5.42282E-03 | -1.32665E-02 | 1.94497E-02 | -1.91967E-02 | -5.18466E-03 | 0 |
| 3 | -1.132 | -4.75171E-02 | -2.13608E-02 | 9.22856E-03 | -6.73286E-03 | -5.18466E-03 | 0 |
| 4 | -0.638 | -6.15188E-02 | -1.79612E-02 | 1.89328E-02 | 1.80698E-03 | -5.18466E-03 | -1E-06 |
| 5 | -0.638 | 1.51281E-03 | -7.49025E-04 | -4.3651E-03 | 1.9349E-02 | -5.18466E-03 | 0 |
| 6 | 11.806 | -2.53073E-03 | -2.22078E-02 | 9.10678E-03 | -8.28913E-04 | 0 | 0 |
| 7 | 12.64 | 6.54414E-03 | -1.76564E-02 | -1.90853E-02 | 1.30128E-02 | 0 | 0 |
| 8 | -3.428 | -6.43549E-02 | 1.07122E-02 | -3.2414E-03 | 2.44934E-03 | 0 | 0 |
| 9 | -9.434 | -5.06133E-02 | 5.36974E-03 | 2.44905E-03 | -3.5922E-04 | 0 | 0 |
| 10 | -9.434 | -5.61038E-02 | 1.38799E-02 | -3.24067E-03 | 2.79623E-04 | 1E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.34 | mm | 0.084 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.192 mm follows from the table.
