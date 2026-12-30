# Miniature camera lens, 2 elements

- lens: US8023204B2/embodiment-2
- source: US8023204B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.129
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by E-Pin Optical Industry Co., Ltd. from the patent "Compact short back
focus imaging lens system with two lenses". It has 2 elements and 4 aspheric surfaces. The focal
length is 3.129 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9371 | 0.824 | 1.587 / 60 | element 1, asphere, stop |
| 2 | 1.5 | 0.452 | air | asphere |
| 3 | -3.3205 | 1.085 | 1.587 / 60 | element 2, asphere |
| 4 | -3.8901 | 0.313 | air | asphere |
| 5 | infinity | 0.7 | 1.517 / 64.17 |  |
| 6 | infinity | 0.222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.30726 | -1.2599E-01 | 1.8009E+00 | -1.4144E+01 | 5.9403E+01 | -1.3158E+02 | 1.2121E+02 |
| 2 | 2.2171 | 4.1705E-02 | 5.4018E-01 | -1.5075E+00 | 8.2928E+00 | -6.5863E+00 | 0 |
| 3 | 12.77 | -1.8944E-01 | -5.1639E-01 | 1.0845E+00 | -2.4199E+00 | 0 | 0 |
| 4 | 15.449 | -3.0803E-02 | -8.6594E-02 | -3.2235E-02 | 2.2793E-01 | -2.6552E-01 | 1.2771E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.222 | mm | 0.062 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 3.129 | mm | 0.0186 | printed | List 3 in text.md (fs) |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A14 of surfaces 1 and 4 is broken by a line end in the text ("1- .2121E+02"). The positive sign
  gives the smallest blur on the axis.
- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
