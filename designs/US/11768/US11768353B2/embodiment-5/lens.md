# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-5
- source: US11768353B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm.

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
| 1 | infinity | -0.081 | air | 0 in the patent, stop |
| 2 | 1.6131 | 0.5995 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 350 | 0.2652 | air | 2 in the patent, asphere |
| 4 | 98.8033 | 0.2443 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0305 | 0.3151 | air | 4 in the patent, asphere |
| 6 | -5.404 | 0.7222 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7468 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.6302 | 0.4028 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6135 | 0.5664 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3944 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.7142E-02 | 2.2909E-01 | -4.1095E+00 | 3.284E+01 | -1.6024E+02 | 4.7771E+02 | -8.5206E+02 |
| 3 | 0 | -1.8474E-01 | -2.5931E-01 | 3.7828E+00 | -3.1822E+01 | 1.522E+02 | -4.3205E+02 | 7.2289E+02 |
| 4 | 0 | -3.5086E-01 | 3.9545E-01 | -2.0987E+00 | 1.2862E+01 | -4.1886E+01 | 9.0739E+01 | -1.2973E+02 |
| 5 | 15.7888 | -3.2419E-01 | 1.8039E+00 | -1.536E+01 | 8.7097E+01 | -3.085E+02 | 6.9404E+02 | -9.6033E+02 |
| 6 | 10.8791 | -4.287E-02 | 9.4022E-01 | -7.1528E+00 | 2.5552E+01 | -5.4857E+01 | 7.3003E+01 | -5.8221E+01 |
| 7 | -1 | 7.815E-01 | -2.6179E+00 | 7.3749E+00 | -1.6133E+01 | 2.537E+01 | -2.7134E+01 | 1.8589E+01 |
| 8 | 0 | -4.9189E-01 | 2.8425E-01 | 1.295E-02 | -1.1932E-01 | 8.0449E-02 | -2.0241E-02 | -2.4668E-03 |
| 9 | -4.4936 | -2.6388E-01 | 2.6529E-01 | -2.1286E-01 | 1.2712E-01 | -5.3728E-02 | 1.5045E-02 | -2.5451E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.3404E+02 | -3.4452E+02 |
| 3 | -6.5897E+02 | 2.5242E+02 |
| 4 | 1.0907E+02 | -4.0391E+01 |
| 5 | 7.4378E+02 | -2.4646E+02 |
| 6 | 2.523E+01 | -4.5555E+00 |
| 7 | -7.2857E+00 | 1.2299E+00 |
| 8 | 2.2462E-03 | -3.1417E-04 |
| 9 | 2.2065E-04 | -6.4463E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.043 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
