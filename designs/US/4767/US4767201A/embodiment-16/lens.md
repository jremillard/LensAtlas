# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-16
- source: US4767201A
- example: Embodiment 16 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.32 | 8.33 | 1.60311 / 60.7 | element 1 |
| 2 | 55.337 | 3.24 | air |  |
| 3 | -54.13 | 1.62 | 1.84666 / 23.9 | element 2, asphere |
| 4 | 96.987 | 3.64 | air |  |
| 5 | 73.386 | 6.33 | 1.62004 / 36.3 | element 3 |
| 6 | -47.064 | 21.79 | air | asphere |
| 7 | -17.232 | 2.59 | 1.51633 / 64.1 | element 4 |
| 8 | -27.933 | 45.99 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.00780476 | 3.15832E-03 | 0 | -7.66356E-07 | -1.74668E-07 | 3.54579E-09 | 1.44634E-10 | 3.29743E-12 | 6.57642E-14 | 1.26429E-15 |
| 6 | -0.0247636 | 3.30124E-04 | 0 | 1.17172E-07 | 3.92609E-09 | 7.15251E-11 | 1.02301E-12 | 1.29894E-14 | 0 | 1.75108E-18 |
| 8 | -1.16547 | 1.00707E-03 | -5.21807E-06 | -5.18492E-06 | -2.10518E-07 | 7.36724E-10 | 4.91282E-11 | -1.08889E-11 | -1.40018E-13 | -7.25212E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 16 in text.md |
| bf | paraxial focus from the last surface |  | 45.99 | mm | 0.6 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first thickness is printed as 9.33. 8.33 is meant: the printed total length 47.54 and the
  image distance follow then to 0.06 mm.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
