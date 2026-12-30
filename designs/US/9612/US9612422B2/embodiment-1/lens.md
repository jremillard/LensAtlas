# Miniature camera lens, 5 elements, 4.554 mm, f/2.3

- lens: US9612422B2/embodiment-1
- source: US9612422B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.554
- f_number: 2.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Photographing lens system". It has 5
elements and 9 aspheric surfaces. The focal length is 4.554 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3257 | air |  |
| 2 | 1.5994 | 0.6707 | 1.5465 / 56.093 | element 1, asphere |
| 3 | infinity | 0.08 | air |  |
| 4 | -26.4725 | 0.22 | 1.6483 / 22.434 | element 2, asphere |
| 5 | 4.2325 | 0.4495 | air | asphere |
| 6 | -34.1499 | 0.5468 | 1.5465 / 56.093 | element 3, asphere |
| 7 | -6.8385 | 0.2813 | air | asphere |
| 8 | -2.4986 | 0.4846 | 1.5465 / 56.093 | element 4, asphere |
| 9 | -2.6945 | 0.3507 | air | asphere |
| 10 | 5.1061 | 1.3677 | 1.534 / 55.856 | element 5, asphere |
| 11 | 2.1012 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.5297 / 39.068 |  |
| 13 | infinity | 0.4691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.0465 | 4.8E-03 | 2.25E-02 | -4.55E-02 | 4.82E-02 | -2.21E-02 | 0 |
| 4 | 0 | -1.76E-02 | 5.89E-02 | -3.73E-02 | 3.97E-02 | -7.2E-03 | 0 |
| 5 | 0.2717 | -1.63E-02 | 8.45E-02 | -3.06E-02 | 5.3E-03 | 5.16E-02 | 0 |
| 6 | 0 | -1.059E-01 | -1.44E-02 | -1.59E-02 | 4.1E-03 | 3.13E-02 | 0 |
| 7 | 0 | -3.17E-02 | -7.41E-02 | 2.98E-02 | 1.2E-03 | 4.7E-03 | 0 |
| 8 | -19.0591 | -4.82E-02 | 2.4E-03 | -2.27E-02 | 1.03E-02 | 4E-04 | 3.6E-03 |
| 9 | -0.4489 | -8.7E-03 | 2E-03 | 1.13E-02 | -4.3E-03 | -1E-04 | 4E-04 |
| 10 | -44.0324 | -1.042E-01 | 2.55E-02 | -8E-04 | -2E-04 | 0 | 0 |
| 11 | -4.5982 | -4.66E-02 | 1.32E-02 | -2.7E-03 | 3E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5542 | mm | 0.0182 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
