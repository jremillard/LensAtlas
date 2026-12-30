# Camera lens, 5 elements

- lens: US8456564B2/table-33
- source: US8456564B2
- example: Table 33, in text.md
- type: camera lens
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

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, and mobile
terminal". It has 5 elements and 5 aspheric surfaces. The patent prints no focal length; the table gives 2.65 mm.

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
| 1 | 0.874 | 0.232 | 1.52 / 57 | element 1, asphere |
| 2 | infinity | 0.4 | 1.474 / 56.4 | stop |
| 3 | infinity | 0.05 | 1.55 / 32 | element 2 |
| 4 | 1.846 | 0.279 | air | asphere |
| 5 | -4.004 | 0.05 | 1.52 / 57 | element 3, asphere |
| 6 | infinity | 0.4 | 1.474 / 56.4 |  |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 0.05 | air |  |
| 9 | 1.72 | 0.16 | 1.52 / 57 | element 4, asphere |
| 10 | infinity | 0.4 | 1.474 / 56.4 |  |
| 11 | infinity | 0.196 | 1.55 / 32 | element 5 |
| 12 | 2.093 | 0.432 | air | asphere |
| 13 | infinity | 0.4 | 1.516 / 64.16 |  |
| 14 | infinity | 0.076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.3013 | 2.864E-02 | 7.652E-01 | -5.27E+00 | 2.736E+01 | -8.298E+01 | 1.138E+02 |
| 4 | 12.26 | 5.674E-02 | 5.807E-01 | -9.555E+00 | -7.038E+00 | 3.234E+02 | -1.045E+03 |
| 5 | 8.347 | 3.443E-01 | -1.202E+00 | 2.433E-01 | -4.89E-01 | 0 | 0 |
| 9 | -41.69 | 8.85E-02 | -8.152E-01 | 1.359E+00 | -9.521E-01 | 3.136E-01 | -4.176E-02 |
| 12 | -34.29 | 7.345E-03 | -1.608E-01 | 8.299E-02 | -1.406E-02 | -6.955E-03 | 3.822E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.076 | mm | 0.053 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.65 mm follows from the table.
