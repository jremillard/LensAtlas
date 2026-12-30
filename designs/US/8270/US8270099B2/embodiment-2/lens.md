# Miniature camera lens, 2 elements

- lens: US8270099B2/embodiment-2
- source: US8270099B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hon Hai Precision Industry Co., Ltd. from the patent "Compact lens
system". It has 2 elements and 4 aspheric surfaces. The patent prints no focal length; the table
gives 1.657 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 0.6 | 0.39 | 1.53 / 56 | element 1, asphere |
| 3 | 1.19 | 0.48 | air | asphere |
| 4 | 2.3 | 0.4 | 1.58 / 31 | element 2, asphere |
| 5 | 3.1 | 0.06 | air | asphere |
| 6 | infinity | 0.21 | 1.52 / 58.6 |  |
| 7 | infinity | 0.05 | air |  |
| 8 | infinity | 0.4 | 1.52 / 58.6 |  |
| 9 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4.264 | 2.5635E+00 | -5.1029E+00 | 2.11922E+01 | -2.44866E+01 |
| 3 | 2.4026 | 1.4113E+00 | -1.68679E+01 | 2.127956E+02 | -5.902169E+02 |
| 4 | -126.0165 | -3.7E-01 | -5.5929E+00 | 3.02835E+01 | -7.87899E+01 |
| 5 | 0.6002 | -7.671E-01 | 8.38E-02 | 9.008E-01 | -2.6597E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.08 | mm | 0.033 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 1.657 mm follows from the table.
