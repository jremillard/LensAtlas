# Miniature camera lens, 6 elements, 3.685 mm, f/2

- lens: US10641995B2/embodiment-1
- source: US10641995B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.685
- f_number: 2
- half_field_deg: 43.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.685 mm at f/2, with a half field of 43.62
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.12 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.508 | 0.241 | 1.5637 / 47.4 | element 1, asphere |
| 2 | 3.365 | 0.051 | air | asphere |
| 3 | 3.083 | 0.64 | 1.562 / 70 | element 2, asphere |
| 4 | 27.073 | 0.062 | air | asphere |
| 5 | 3.787 | 0.227 | 1.6594 / 23.5 | element 3, asphere |
| 6 | 2.421 | 0.184 | air | asphere |
| 7 | 5.75 | 0.532 | 1.5479 / 70 | element 4, asphere |
| 8 | -38.786 | 0.462 | air | asphere |
| 9 | -3.838 | 0.453 | 1.6583 / 55.69 | element 5, asphere |
| 10 | -6.384 | 0.083 | air | asphere |
| 11 | 1.644 | 0.965 | 1.7332 / 52.47 | element 6, asphere |
| 12 | 1.381 | 0.478 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25451 | -2.4011522E-02 | -1.1983676E-02 | -1.3651532E-02 | 2.8832384E-02 | 9.28073E-04 | -5.937626E-03 | -1.08E-02 |
| 2 | 4.0562 | -1.6513119E-02 | -6.1642031E-02 | 4.3169559E-02 | 1.5171841E-02 | -2.5138313E-02 | -3.2221618E-02 | 8.162456E-03 |
| 3 | 6.9074 | 6.959994E-03 | -5.8958736E-02 | -4.1225965E-02 | 2.3709119E-02 | -7.900665E-03 | 1.2692363E-02 | -6.1588381E-02 |
| 4 | -2492.9 | -6.9369231E-02 | 2.2028874E-02 | -1.3131267E-01 | 5.9302522E-02 | 9.464364E-03 | -1.3875917E-02 | 2.71313E-04 |
| 5 | -8.9493 | -1.490426E-01 | 3.1065509E-02 | -2.5922534E-02 | -3.2706047E-02 | 8.3905269E-02 | -3.3523736E-02 | 1.004865E-03 |
| 6 | -9.5507 | -1.9510518E-02 | 3.5092015E-02 | -1.3457441E-01 | 2.0279574E-01 | -1.2299676E-01 | 3.3386029E-02 | -4.255623E-03 |
| 7 | -37.371 | 6.107625E-03 | -1.4266833E-02 | 6.6758672E-02 | -5.5905598E-02 | -2.534273E-03 | 2.49E-02 | -9.03E-03 |
| 8 | 772.12 | -1.9105771E-02 | -8.0594128E-02 | 1.2576595E-01 | -9.6663828E-02 | 4.2860242E-02 | -6.48E-03 | -2.67E-04 |
| 9 | -77.309 | 1.4287852E-01 | -2.9562355E-01 | 3.9374745E-01 | -4.3846993E-01 | 3.05E-01 | -1.16E-01 | 1.78E-02 |
| 10 | -4.7333 | -9.4200492E-02 | 2.1119092E-01 | -2.6282562E-01 | 1.74E-01 | -6.52E-02 | 1.27E-02 | -9.78E-04 |
| 11 | -11.784 | -9.4200492E-02 | 3.0885137E-02 | -3.190523E-03 | 4.97139E-05 | 4.20808E-05 | 1.51E-06 | -9.97E-07 |
| 12 | -5.6793 | -1.3769629E-01 | 1.5909245E-02 | -2.684697E-03 | 1.83E-04 | 2.8E-06 | -6.45E-07 | -3.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.685 | mm | 0.0147 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
- Unclear: the patent prints the same A4 for surfaces 10 and 11, to the last digit, in every
  embodiment of this family. One of them must be a copying fault, most likely the one of surface 11,
  and the true value is lost. The table is kept as printed; light from the edge of the field is not
  focused sharply.
