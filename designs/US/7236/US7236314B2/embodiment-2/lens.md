# Miniature camera lens, 3 elements, 3.88 mm

- lens: US7236314B2/embodiment-2
- source: US7236314B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Asia Optical Co., Inc. from the patent "Compact lens system". It has 3
elements and 5 aspheric surfaces. The focal length is 3.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.35 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.302729 | 1 | 1.5435 / 56.8 | element 1, asphere |
| 2 | 2.455596 | 0.7 | air | asphere |
| 3 | -0.9016507 | 0.6 | 1.5854 / 30 | element 2, asphere |
| 4 | -1.292029 | 0.15 | air | asphere |
| 5 | 4.69296 | 1.087694 | 1.7725 / 49.6 | element 3, asphere |
| 6 | infinity | 1.573914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 7.1601115E-02 | 9.8254298E-03 | 3.0663971E-02 | 5.7634682E-03 |
| 2 | -2.688061 | 5.6715468E-02 | 2.923955E-01 | -6.067898E-01 | 0 |
| 3 | 0.462812 | -4.6354069E-02 | 1.0887971E+00 | -2.6668051E+00 | 3.3613864E+00 |
| 4 | 0.1123836 | 1.9152606E-02 | 4.552446E-02 | 0 | 0 |
| 5 | 0 | 2.8285403E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
