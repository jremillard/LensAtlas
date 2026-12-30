# Miniature camera lens, 7 elements, 1.88 mm

- lens: US12164082B2/embodiment-5
- source: US12164082B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 1.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3402 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.335 | 1.78 / 49.6 | element 1, asphere |
| 2 | 2.9147 | 0.3552 | air | asphere |
| 3 | 11.6815 | 0.5262 | 1.55 / 56.1 | element 2, asphere |
| 4 | -6.2859 | 0.04 | air | asphere |
| 5 | 2.0576 | 0.25 | 1.67 / 20.4 | element 3, asphere |
| 6 | 1.7717 | 0.05 | air | asphere |
| 7 | 1.8353 | 0.8601 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.2844 | 0.0482 | air | asphere |
| 9 | -2.2728 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | -3.7684 | 0.1565 | air | asphere |
| 11 | 25.0259 | 0.2879 | 1.65 / 23.5 | element 6, conic |
| 12 | 21.8734 | 0.03 | air | conic |
| 13 | 0.6864 | 0.2992 | 1.54 / 55.9 | element 7, conic |
| 14 | 0.5073 | 0.6545 | air | conic |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.8481 | 3.8796E-01 | -3.6084E-01 | 3.5839E-01 | -2.1437E-01 | 5.8541E-02 | 0 | 0 |
| 2 | -26.7911 | 8.5178E-01 | -6.3294E-01 | 2.4771E+00 | -5.0508E+00 | 7.8361E+00 | 0 | 0 |
| 3 | -0.7981 | 1.4237E-01 | -3.9344E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -43.5341 | -5.9247E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5.8071 | -5.5016E-01 | -5.5965E-01 | 1.5411E+00 | -6.8697E+00 | 1.4518E+01 | -1.1482E+01 | 0 |
| 6 | -9.5225 | -1.2506E-01 | -1.7577E-01 | -8.5824E-02 | 1.5768E-01 | -4.6567E-02 | 0 | 0 |
| 7 | 2.1246 | -3.9596E-01 | 6.9329E-01 | -1.2832E+00 | 2.2407E+00 | -3.3563E+00 | 2.8091E+00 | -9.509E-01 |
| 8 | -0.2684 | -1.0195E+00 | 5.3471E+00 | -1.5073E+01 | 2.6417E+01 | -2.6966E+01 | 1.451E+01 | -3.1636E+00 |
| 9 | 3.2815 | -1.0801E+00 | 6.1707E+00 | -1.7522E+01 | 3.0879E+01 | -3.2129E+01 | 1.7983E+01 | -4.1995E+00 |
| 10 | 4.5658 | -1.5465E-02 | 2.444E-01 | -1.2431E+00 | 2.5177E+00 | -2.0136E+00 | 6.1414E-01 | -3.8808E-02 |
| 11 | -2.3012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | -29.4346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -0.8768 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.6137 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.066 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 1.934 mm and the patent prints 1.88. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- **Doubtful values:** the patent prints 0 for all terms of surfaces 11 to 14, but not in
  Embodiments 1 to 4. The lens is not sharp with the printed table, so these numbers are probably
  missing in the patent.
