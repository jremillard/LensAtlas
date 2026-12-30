# Miniature camera lens, 6 elements, 3.82 mm

- lens: US10859796B2/embodiment-3
- source: US10859796B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3511 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7842 | 0.817 | 1.62 / 64.1 | element 1, asphere |
| 2 | -204.9033 | 0.0471 | air | asphere |
| 3 | 17.0302 | 0.2403 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.0836 | 0.3422 | air | asphere |
| 5 | -183.0985 | 0.6731 | 1.55 / 56.1 | element 3, asphere |
| 6 | -524.3826 | 0.3244 | air | asphere |
| 7 | -10.8785 | 0.4204 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.839 | 0.03 | air | asphere |
| 9 | 38.4549 | 0.35 | 1.65 / 23.5 | element 5, asphere |
| 10 | -25.0081 | 0.1026 | air | asphere |
| 11 | 8.8404 | 0.3581 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.3043 | 0.4978 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.3343 | 5.7398E-02 | 3.7527E-02 | -1.5996E-01 | 2.5988E-01 | -2.4032E-01 | 1.1312E-01 | -2.1899E-02 |
| 2 | -80 | -1.1782E-01 | 3.4423E-01 | -5.8428E-01 | 5.6357E-01 | -3.2591E-01 | 1.0928E-01 | -1.8318E-02 |
| 3 | 80 | -1.6921E-01 | 6.356E-01 | -1.144E+00 | 1.3546E+00 | -1.0119E+00 | 4.6845E-01 | -1.0376E-01 |
| 4 | -23.7094 | 1.6396E-02 | 2.1256E-01 | -3.0961E-01 | 5.985E-03 | 7.5499E-01 | -1.0248E+00 | 4.8868E-01 |
| 5 | -80 | -1.1151E-01 | -1.3488E-01 | 7.0287E-01 | -2.0639E+00 | 3.2877E+00 | -2.7606E+00 | 9.9463E-01 |
| 6 | 80 | -8.6368E-02 | 1.6281E-02 | -1.5233E-01 | 2.2379E-01 | -1.5686E-01 | 5.5324E-02 | -4.4032E-03 |
| 7 | 6.8274 | 4.149E-02 | 5.8795E-02 | -1.4831E-01 | 7.199E-02 | 1.2901E-03 | -1.5E-02 | 4.2654E-03 |
| 8 | -12.7501 | -5.4914E-02 | 1.426E-01 | -1.7289E-01 | 1.2654E-01 | -5.4654E-02 | 1.2391E-02 | -1.1399E-03 |
| 9 | -68.9524 | 1.3587E-01 | -3.254E-01 | 1.8288E-01 | -3.852E-02 | -9.5312E-05 | 1.2107E-03 | -1.3247E-04 |
| 10 | 51.4808 | 2.4095E-01 | -4.5694E-01 | 3.2287E-01 | -1.295E-01 | 3.1508E-02 | -4.2899E-03 | 2.4835E-04 |
| 11 | -0.8744 | -1.9726E-01 | 1.5906E-02 | 5.6164E-02 | -2.9409E-02 | 6.6491E-03 | -7.3602E-04 | 3.2644E-05 |
| 12 | -7.0928 | -1.8024E-01 | 1.1157E-01 | -4.2038E-02 | 9.4157E-03 | -1.2629E-03 | 9.3904E-05 | -2.9232E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.84662). The
  patent means something else, or the number was misread.
