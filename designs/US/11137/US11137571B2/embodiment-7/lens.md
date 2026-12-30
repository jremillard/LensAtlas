# Miniature camera lens, 4 elements, 2.61 mm

- lens: US11137571B2/embodiment-7
- source: US11137571B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6148 | 0.6139 | 1.62 / 23.5 | element 1, asphere |
| 2 | 3.7759 | 0.1356 | air | asphere |
| 3 | infinity | 0.4505 | air | stop in the patent, stop |
| 4 | 2.6204 | 0.3444 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | 3.3989 | 0.2936 | air | 4 in the patent, asphere |
| 6 | 22.0369 | 0.4955 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.2231 | 0.1641 | air | 6 in the patent, asphere |
| 8 | -34.1148 | 0.26 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 1.389 | 0.1824 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4501 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2419 | -1.0082E-02 | -1.3226E-02 | 2.9056E-03 | 6.9244E-03 | -3.1481E-02 | 2.1629E-02 | -5.1705E-03 |
| 2 | -3.2904 | -2.4608E-02 | 2.0413E-03 | -2.4382E-02 | -1.4647E-02 | -1.0636E-02 | 5.0419E-02 | -2.5124E-02 |
| 4 | -33.8623 | 2.3108E-02 | -4.9641E-02 | -2.4065E-01 | 2.4119E-01 | 1.8248E-02 | -6.8138E-02 | 2.298E-02 |
| 5 | -5.092 | -7.2907E-02 | -3.6797E-02 | -1.1042E-01 | 1.7116E-01 | -2.1745E-01 | 1.2981E-01 | 1.4286E-02 |
| 6 | 0 | 7.8851E-02 | -1.0625E-01 | 1.0834E-01 | -2.3351E-01 | 1.7066E-01 | -7.9201E-02 | 1.5354E-02 |
| 7 | -12.4622 | -8.7334E-02 | 1.2519E-01 | -5.9275E-02 | 8.5334E-03 | -5.634E-04 | 1.7758E-05 | -2.1705E-07 |
| 8 | -15.9809 | -1.6032E-02 | -6.5518E-01 | 8.578E-01 | -4.8134E-01 | 1.4193E-01 | -2.1562E-02 | 1.3338E-03 |
| 9 | -3.9092 | -2.0882E-01 | 4.6067E-02 | 3.2161E-02 | -2.3506E-02 | 3.8837E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
