# Miniature camera lens, 5 elements

- lens: US10481366B2/embodiment-1
- source: US10481366B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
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

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens unit".
It has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 4.947 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0315 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.763 | 0.9 | 1.534 / 56.2 | element 1, asphere |
| 2 | -5.672 | 0.063 | air | asphere |
| 3 | -9.198 | 0.364 | 1.614 / 25.6 | element 2, asphere |
| 4 | 4.163 | 0.308 | air | asphere |
| 5 | 14.875 | 0.551 | 1.534 / 56.2 | element 3, asphere |
| 6 | 11.495 | 0.305 | air | asphere |
| 7 | -4.748 | 0.9 | 1.614 / 25.6 | element 4, asphere |
| 8 | -5.587 | 0.058 | air | asphere |
| 9 | 2.809 | 0.9 | 1.534 / 56.2 | element 5, asphere |
| 10 | 1.784 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.197 |  |
| 12 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.0691 | 1.2819E-02 | -1.2774E-02 | 7.1902E-03 | -1.907E-02 | 0 |
| 2 | -36.984 | -7.3735E-03 | -7.9849E-02 | 2.3367E-02 | 2.6266E-03 | 0 |
| 3 | 0 | 7.4005E-02 | -7.3221E-02 | 1.9838E-02 | 2.5006E-02 | 0 |
| 4 | 14.763 | 2.4962E-02 | 1.1805E-02 | -1.7987E-02 | 1.034E-02 | 0 |
| 5 | 0 | -6.9792E-02 | -7.6877E-03 | 3.2156E-02 | -3.1754E-02 | 0 |
| 6 | 0 | -6.8123E-03 | -8.2799E-02 | 5.8992E-02 | -2.0776E-02 | 0 |
| 7 | -101.54 | -1.1014E-03 | -1.7923E-02 | -6.7548E-02 | 5.6115E-02 | -1.8166E-02 |
| 8 | -7.9624 | 3.4197E-02 | -3.3333E-02 | 7.9714E-03 | -6.9532E-04 | 1.0098E-05 |
| 9 | -10.389 | -9.0596E-02 | 2.2209E-02 | -3.7819E-03 | 5.0937E-04 | -4.6163E-05 |
| 10 | -6.3248 | -4.9536E-02 | 1.1043E-02 | -1.978E-03 | 1.9725E-04 | -9.8808E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.7 | mm | 0.099 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.947 mm follows from the table.
- The patent prints A4 of surface 6 as 6.8123E-03. With -0.0068123 the image of a point is 0.1 um
  wide per mm of focal length in place of 4, so the printed number is a misprint. The table has the
  corrected number.
