# Camera lens, 6 elements

- lens: US8456564B2/table-35
- source: US8456564B2
- example: Table 35, in text.md
- type: camera lens
- elements: 6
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

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, and mobile
terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.781 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.82 | 0.233 | 1.52 / 57 | element 1, asphere |
| 2 | infinity | 0.3 | 1.474 / 56.4 | stop |
| 3 | infinity | 0.05 | 1.55 / 32 | element 2 |
| 4 | 2.017 | 0.369 | air | asphere |
| 5 | -2.302 | 0.113 | 1.55 / 32 | element 3, asphere |
| 6 | infinity | 0.3 | 1.474 / 56.4 |  |
| 7 | infinity | 0.25 | 1.52 / 57 | element 4 |
| 8 | -324.731 | 0.151 | air | asphere |
| 9 | 1.397 | 0.25 | 1.52 / 57 | element 5, asphere |
| 10 | infinity | 0.3 | 1.474 / 56.4 |  |
| 11 | infinity | 0.114 | 1.52 / 57 | element 6 |
| 12 | 1.377 | 0.369 | air | asphere |
| 13 | infinity | 0.3 | 1.516 / 64.14 |  |
| 14 | infinity | 0.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.3732 | -9.682E-02 | 3.722E-01 | -1.991E+00 | 2.404E+00 | 0 |
| 4 | 10.97 | 1.206E-01 | -5.657E-01 | 2.056E+00 | -3.087E-01 | 0 |
| 5 | 15.87 | 2.494E-02 | -1.244E+00 | 1.218E+00 | 6.707E+00 | -2.423E+01 |
| 8 | 30 | -4.035E-01 | 2.869E-01 | -2.112E-02 | -5.881E-02 | 5.251E-03 |
| 9 | -0.7954 | -6.14E-01 | 3.366E-01 | -6.98E-03 | -5.178E-02 | 1.279E-02 |
| 12 | -2.468 | -2.468E-01 | 9.872E-02 | -3.893E-02 | 1.152E-02 | -1.375E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.077 | mm | 0.056 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.781 mm follows from the table.
