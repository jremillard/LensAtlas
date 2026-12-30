# Miniature camera lens, 6 elements

- lens: US8000037B2/table-23
- source: US8000037B2
- example: Table 23, in text.md
- type: miniature camera lens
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

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.768 mm.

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
| 1 | 0.91943828 | 0.35 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.3 | 1.544199 / 53.2967 | stop |
| 3 | infinity | 0.08 | 1.5834 / 33 | element 2 |
| 4 | 5.098205521 | 0.433880209 | air | asphere |
| 5 | -4.421225003 | 0.228277473 | 1.5834 / 33 | element 3, asphere |
| 6 | infinity | 0.837025075 | 1.544199 / 53.2967 |  |
| 7 | infinity | 0.235512629 | 1.5834 / 33 | element 4 |
| 8 | -4841.630659 | 0.175353855 | air | asphere |
| 9 | -2.249430254 | 0.05 | 1.5737 / 29 | element 5, asphere |
| 10 | infinity | 0.3 | 1.544199 / 53.2967 |  |
| 11 | infinity | 0.13 | 1.5737 / 29 | element 6 |
| 12 | 8.115939852 | 0.059298284 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2649 | -3.276E-02 | -4.623E-01 | 1.943E+00 | -3.188E+00 | -8.833E+00 | 3.21E+01 | -3.028E+01 |
| 4 | 11.68 | 1.526E-02 | -3.562E-01 | 2.877E+00 | -9.897E+00 | -4.463E+00 | 5.492E+01 | 1.366E+01 |
| 5 | -83.73 | -5.455E-01 | 4.82E-01 | -5.916E+00 | 8.235E+00 | 1.492E+01 | -5.982E+01 | -2.928E+01 |
| 8 | -10000000 | 7.988E-02 | -1.004E-01 | 4.348E-02 | 6.842E-04 | -8.038E-03 | -8.393E-04 | 1.066E-03 |
| 9 | -1.225 | 1.379E-01 | -2.145E-02 | -4.077E-03 | 7.149E-04 | 5.859E-04 | -1.071E-04 | 0 |
| 12 | -10000000 | 2.209E-01 | -3.185E-01 | 1.522E-01 | -1.965E-02 | -5.821E-03 | 8.209E-04 | 3.986E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5.518E+00 | 2.944E+00 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.829E+01 | -2.395E+02 |
| 8 | 2.797E-04 | -1.176E-04 |
| 9 | 0 | 0 |
| 12 | 2.247E-05 | -2.661E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.0592983 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.768 mm follows from the table.
