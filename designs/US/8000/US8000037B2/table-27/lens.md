# Miniature camera lens, 6 elements

- lens: US8000037B2/table-27
- source: US8000037B2
- example: Table 27, in text.md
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
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.767 mm.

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
| 1 | 0.9554525843 | 0.35 | 1.48749 / 70.45 | element 1, asphere |
| 2 | infinity | 0.307632346 | 1.48749 / 70.44 | stop |
| 3 | infinity | 0.085 | 1.58913 / 61.1131 | element 2 |
| 4 | 15.28290012 | 0.441 | air | asphere |
| 5 | -3.910270565 | 0.080659231 | 1.58913 / 61.1131 | element 3, asphere |
| 6 | infinity | 1 | 1.48749 / 70.44 |  |
| 7 | infinity | 0.21086471 | 1.58913 / 61.1131 | element 4 |
| 8 | 71.53238676 | 0.164875216 | air | asphere |
| 9 | -1.898137458 | 0.05 | 1.58913 / 61.1131 | element 5, asphere |
| 10 | infinity | 0.3 | 1.693858 / 53.8728 |  |
| 11 | infinity | 0.13 | 1.58913 / 61.1131 | element 6 |
| 12 | -9.9155011 | 0.059142514 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2426 | -4.873E-02 | -4.346E-01 | 1.915E+00 | -3.873E+00 | -1.018E+01 | 4.091E+01 | -2.376E+01 |
| 4 | -596.4 | -3.266E-02 | -2.6E-01 | 8.102E-01 | -1.361E+00 | -2.056E+01 | 5.747E+01 | 1.366E+01 |
| 5 | 20.1 | -4.344E-01 | 6.23E-01 | -7.056E+00 | 1.064E+01 | 1.072E+01 | -5.06E+01 | -3.04E+01 |
| 8 | -100000000000 | 9.34E-02 | -1.184E-01 | 3.492E-02 | 4.19E-03 | -7.508E-03 | -5.305E-04 | 1.281E-03 |
| 9 | -15.79 | 4.223E-02 | -2.043E-02 | -2.452E-03 | 3.037E-03 | 8.711E-04 | -3.629E-04 | 0 |
| 12 | -100000000 | 2.349E-01 | -3.394E-01 | 1.61E-01 | -1.859E-02 | -6.069E-03 | 7.015E-04 | 2.949E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.537E+00 | -5.419E+01 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -8.285E+01 | -2.395E+02 |
| 8 | 2.424E-04 | -1.494E-04 |
| 9 | 0 | 0 |
| 12 | 3.513E-05 | -2.125E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.0591425 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.767 mm follows from the table.
