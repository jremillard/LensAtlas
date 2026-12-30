# Miniature camera lens, 4 elements, 2.78 mm

- lens: US11768353B2/embodiment-8
- source: US11768353B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.78 mm.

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
| 1 | infinity | -0.076 | air | 0 in the patent, stop |
| 2 | 1.7241 | 0.7336 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -84.7556 | 0.2926 | air | 2 in the patent, asphere |
| 4 | 6.9499 | 0.2466 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4083 | 0.2458 | air | 4 in the patent, asphere |
| 6 | 500 | 0.7957 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.6698 | 0.03 | air | 6 in the patent, asphere |
| 8 | 150 | 0.4077 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6703 | 0.5199 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.348 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2212 | -6.5905E-02 | 6.2318E-01 | -1.0028E+01 | 8.6871E+01 | -4.621E+02 | 1.5211E+03 | -3.0173E+03 |
| 3 | 99 | -2.3411E-01 | 8.327E-01 | -7.0883E+00 | 3.8378E+01 | -1.3651E+02 | 3.1216E+02 | -4.3368E+02 |
| 4 | -94.9027 | -6.8461E-01 | 2.7392E+00 | -1.1557E+01 | 2.6858E+01 | -1.024E+01 | -1.0456E+02 | 2.7729E+02 |
| 5 | 4.3801 | -8.182E-01 | 3.2556E+00 | -1.2392E+01 | 3.4148E+01 | -6.631E+01 | 9.0339E+01 | -8.1637E+01 |
| 6 | -99 | -3.3947E-01 | 4.9873E-01 | 8.6527E-01 | -1.0634E+01 | 3.9897E+01 | -8.6058E+01 | 1.0936E+02 |
| 7 | -1.0454 | 7.1129E-01 | -2.6584E+00 | 9.1759E+00 | -2.3421E+01 | 4.1049E+01 | -4.7502E+01 | 3.4341E+01 |
| 8 | 99 | -5.8885E-01 | 1.1284E+00 | -1.4297E+00 | 1.0533E+00 | -3.4439E-01 | -3.4047E-02 | 6.2832E-02 |
| 9 | -5.3761 | -2.8851E-01 | 3.9809E-01 | -4.0354E-01 | 2.6987E-01 | -1.1837E-01 | 3.3544E-02 | -5.8662E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.3011E+03 | -1.5291E+03 |
| 3 | 3.279E+02 | -1.0166E+02 |
| 4 | -3.0061E+02 | 1.2504E+02 |
| 5 | 4.3568E+01 | -1.033E+01 |
| 6 | -7.5088E+01 | 2.1343E+01 |
| 7 | -1.3915E+01 | 2.3952E+00 |
| 8 | -1.8202E-02 | 1.7977E-03 |
| 9 | 5.6831E-04 | -2.2891E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.038 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.755 mm and the patent prints 2.78. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
