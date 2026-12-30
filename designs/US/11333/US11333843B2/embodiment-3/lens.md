# Miniature camera lens, 4 elements, 1.09 mm, f/2.07

- lens: US11333843B2/embodiment-3
- source: US11333843B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: 2.07
- half_field_deg: 37.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.09 mm at
f/2.07, with a half field of 37.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.012 | air | stop |
| 2 | 1.002 | 0.285 | 1.54 / 56 | element 1, asphere |
| 3 | -0.916 | 0.12 | air | asphere |
| 4 | -0.33 | 0.16 | 1.64 / 22.46 | element 2, asphere |
| 5 | -0.564 | 0.02 | air | asphere |
| 6 | -4.014 | 0.198 | 1.54 / 56 | element 3, asphere |
| 7 | -0.519 | 0.02 | air | asphere |
| 8 | 0.627 | 0.149 | 1.64 / 22.46 | element 4, asphere |
| 9 | 0.351 | 0.349 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 |  |
| 11 | infinity | 0.118 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -20.867 | 1.2474E+00 | -3.0047E+01 | 2.5652E+02 | -5.3752E+03 | 4.2924E+04 | -1.9262E+05 | 4.0648E+05 |
| 3 | 3.0678 | -3.3947E+00 | 3.1269E+01 | -7.4639E+02 | 8.5215E+03 | -4.9525E+04 | 1.0994E+05 | 4.5272E+04 |
| 4 | -0.62845 | -3.2572E+00 | 1.0486E+02 | -1.2242E+03 | 9.8442E+03 | -4.5994E+04 | 9.4407E+04 | -2.3993E+04 |
| 5 | 0.15157 | -4.2147E+00 | 8.9127E+01 | -9.072E+02 | 5.5382E+03 | -1.9168E+04 | 2.7384E+04 | -6.5399E+02 |
| 6 | 84.833 | 2.1286E+00 | -1.1597E+01 | 1.0508E+02 | -2.9062E+03 | 3.0133E+04 | -1.3952E+05 | 2.5149E+05 |
| 7 | -8.6378 | 4.1029E+00 | -6.2885E+01 | 5.8619E+02 | -3.2034E+03 | 8.1821E+03 | -1.8397E+03 | -1.4922E+04 |
| 8 | -10.091 | -2.2307E-01 | -6.0676E+01 | 6.0182E+02 | -3.0641E+03 | 7.4042E+03 | -6.6274E+03 | 1.0199E+02 |
| 9 | -4.5639 | -3.4773E+00 | 1.1929E+01 | -2.9418E+01 | 2.1152E+01 | 4.6899E+01 | -7.7023E+01 | -8.9583E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.023 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.107 mm and the patent prints 1.09. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
