# Miniature camera lens, 4 elements, 4.999 mm

- lens: US11009680B2/embodiment-5
- source: US11009680B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.999
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Iris lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 4.999 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.21 | 1.516 / 58.57 |  |
| 2 | infinity | 0.05 | air |  |
| 3 | 1.4406 | 0.6444 | 1.537 / 56.11 | element 1, asphere |
| 4 | 4.019 | 0.4342 | air | asphere |
| 5 | infinity | 0.2667 | air | stop in the patent, stop |
| 6 | 2.0233 | 0.2539 | 1.537 / 56.11 | 5 in the patent, element 2, asphere |
| 7 | 2.0232 | 0.4771 | air | 6 in the patent, asphere |
| 8 | -20.6784 | 0.2415 | 1.622 / 23.53 | 7 in the patent, element 3, asphere |
| 9 | 5.5811 | 0.9394 | air | 8 in the patent, asphere |
| 10 | -6.9237 | 0.4265 | 1.537 / 56.11 | 9 in the patent, element 4, asphere |
| 11 | 33.1379 | 0.8636 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.0472 | -9.6548E-03 | -1.5315E-02 | 1.9948E-02 | -3.4751E-02 | 2.3348E-02 | -8.245E-03 | 0 |
| 4 | -22.1 | 3.2298E-02 | -4.0423E-02 | 3.7414E-02 | -3.8987E-02 | 2.0025E-02 | -5.1452E-03 | 0 |
| 6 | 0.1442 | -7.0031E-02 | -1.3513E-01 | 6.8709E-01 | -1.5674E+00 | 1.9141E+00 | -9.5355E-01 | 0 |
| 7 | 0.4237 | -1.4729E-01 | -1.456E-01 | 6.0604E-01 | -1.6617E+00 | 2.2517E+00 | -1.3353E+00 | 0 |
| 8 | 1 | -3.1556E-01 | -2.8172E-01 | 5.1999E-01 | -1.6965E+00 | 2.4775E+00 | -1.8301E+00 | 0 |
| 9 | -23.9098 | -1.2571E-01 | -4.1381E-02 | 1.2638E-01 | 9.1866E-03 | -7.3151E-02 | 2.9401E-02 | 0 |
| 10 | 1 | -3.5227E-02 | 4.8773E-02 | -1.8465E-02 | 3.4981E-03 | -3.4462E-04 | 1.6716E-05 | -3.1553E-07 |
| 11 | -99 | -7.1113E-02 | 2.5238E-02 | -8.3363E-03 | 1.2339E-03 | -9.133E-05 | 3.4679E-06 | -5.5075E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.999 | mm | 0.02 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
