# Camera lens, 6 elements

- lens: US8456564B2/table-39
- source: US8456564B2
- example: Table 39, in text.md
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
terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.686 mm.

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
| 1 | 0.819 | 0.248 | 1.52 / 57 | element 1, asphere |
| 2 | infinity | 0.35 | 1.474 / 56.4 | stop |
| 3 | infinity | 0.05 | 1.52 / 57 | element 2 |
| 4 | 2.048 | 0.311 | air | asphere |
| 5 | -1.845 | 0.05 | 1.52 / 57 | element 3, asphere |
| 6 | infinity | 0.35 | 1.474 / 56.4 |  |
| 7 | infinity | 0.25 | 1.52 / 57 | element 4 |
| 8 | -3.168 | 0.144 | air | asphere |
| 9 | 2.202 | 0.111 | 1.52 / 57 | element 5, asphere |
| 10 | infinity | 0.35 | 1.474 / 56.4 |  |
| 11 | infinity | 0.145 | 1.55 / 32 | element 6 |
| 12 | 1.43 | 0.311 | air | asphere |
| 13 | infinity | 0.35 | 1.516 / 64.14 |  |
| 14 | infinity | 0.066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.2704 | -5.248E-02 | 1.886E-02 | -3.301E-01 | -2.198E-02 | 0 |
| 4 | 11.79 | 1.022E-01 | -7.89E-01 | 3.276E+00 | -9.879E+00 | 0 |
| 5 | 11.89 | 7.063E-02 | -1.156E+00 | 1.529E+00 | -2.281E+00 | 2.829E+00 |
| 8 | 7.572 | -1.438E-01 | 1.077E-02 | 2.102E-01 | 8.81E-03 | -9.653E-02 |
| 9 | 0.2284 | -6.024E-01 | 4.07E-01 | -2.178E-02 | -6.746E-02 | 1.816E-02 |
| 12 | -4.684 | -2.31E-01 | 8.978E-02 | -3.411E-02 | 9.57E-03 | -7.596E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.066 | mm | 0.054 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.686 mm follows from the table.
