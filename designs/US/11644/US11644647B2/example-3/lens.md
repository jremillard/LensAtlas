# Miniature camera lens, 7 elements

- lens: US11644647B2/example-3
- source: US11644647B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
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

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having seven lenses of various refractive powers". It has 7 elements and 14 aspheric
surfaces. The patent prints no focal length; the table gives 4.26 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1102 | 0.4834 | 1.546 / 56.114 | element 1, asphere |
| 2 | 3.4162 | 0.135 | air | asphere |
| 3 | 3.0558 | 0.6301 | 1.546 / 56.114 | element 2, asphere |
| 4 | -15.1552 | 0.02 | air | asphere |
| 5 | 4.578 | 0.2 | 1.679 / 19.236 | element 3, stop, asphere |
| 6 | 2.2551 | 0.5241 | air | asphere |
| 7 | -1287.3355 | 0.303 | 1.679 / 19.236 | element 4, asphere |
| 8 | -1287.3355 | 0.1843 | air | asphere |
| 9 | 3.2433 | 0.2905 | 1.546 / 56.114 | element 5, asphere |
| 10 | 3.4026 | 0.2823 | air | asphere |
| 11 | 3.428 | 0.3922 | 1.679 / 19.236 | element 6, asphere |
| 12 | 2.7145 | 0.1579 | air | asphere |
| 13 | 1.5516 | 0.5459 | 1.537 / 53.955 | element 7, asphere |
| 14 | 1.3918 | 0.2466 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.166 |  |
| 16 | infinity | 0.679 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.5196 | 6.75E-02 | -6.98E-02 | 2.44E-02 | -5E-04 | -2.17E-02 | 2.06E-02 |
| 2 | -19.661 | 2E-04 | -8.61E-02 | 4.1E-02 | 3E+00 | 2.98E-02 | -3.9E-02 |
| 3 | 0.042 | -3.53E-02 | -3.5E-02 | 2.13E-02 | 1.18E-02 | 3.9E-02 | -6.37E-02 |
| 4 | 0 | 1.38E-02 | -9.06E-02 | 7.7E-02 | 6.51E-02 | -1.861E-01 | 1.549E-01 |
| 5 | -5.6502 | -6.74E-02 | 2.71E-02 | -9E-02 | 3.133E-01 | -4.772E-01 | 3.722E-01 |
| 6 | 0.5327 | -9.5E-02 | 1.043E-01 | -1.591E-01 | 2.628E-01 | -3.071E-01 | 2.264E-01 |
| 7 | 0 | -4.41E-02 | -1.4E-02 | 8E+00 | -6.9E-02 | 2.153E-01 | -2.647E-01 |
| 8 | 0 | -1.4E-02 | -7.65E-02 | 1.75E-02 | 8.13E-02 | -9.77E-02 | 4.53E-02 |
| 9 | -44.395 | 1.485E-01 | -2.238E-01 | 1.807E-01 | -1.245E-01 | 6.73E-02 | -2.62E-02 |
| 10 | -4.0715 | -2.48E-02 | 3.77E-02 | -8.32E-02 | 7.17E-02 | -3.6E-02 | 1.07E-02 |
| 11 | -1.1211 | 4.8E-03 | -1.328E-01 | 1.439E-01 | -1.087E-01 | 4.84E-02 | -1.19E-02 |
| 12 | 0.0464 | -1.304E-01 | 6.07E-02 | -3.8E-02 | 1.25E-02 | -1.8E-03 | 4E-05 |
| 13 | -0.795 | -4E-08 | 1.968E-01 | -5.85E-02 | 1.31E-02 | -2.3E-03 | 3E-04 |
| 14 | -1.3233 | -8E-08 | 1.513E-01 | -6.44E-02 | 2.08E-02 | -4.8E-03 | 7E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.679 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.26 mm follows from the table.
