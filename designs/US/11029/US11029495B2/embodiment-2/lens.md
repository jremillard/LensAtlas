# Miniature camera lens, 5 elements, 7.48 mm

- lens: US11029495B2/embodiment-2
- source: US11029495B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 7.48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0698 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.39.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8714 | 0.9694 | 1.55 / 56.1 | element 1, asphere |
| 2 | -40.0058 | 0.1198 | air | asphere |
| 3 | 6.6828 | 0.4 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.3452 | 0.4809 | air | asphere |
| 5 | 9.3343 | 0.4 | 1.55 / 56.1 | element 3, asphere |
| 6 | 4.026 | 1.6352 | air | asphere |
| 7 | -11.3789 | 0.799 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.7108 | 0.0699 | air | asphere |
| 9 | -2.8149 | 0.4 | 1.54 / 55.8 | element 5, asphere |
| 10 | -16.7246 | 0.7957 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.4992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0409 | 6.6171E-04 | -1.3191E-02 | 4.0959E-02 | -7.7354E-02 | 9.0501E-02 | -6.6421E-02 | 2.9889E-02 | -7.5395E-03 | 8.2176E-04 |
| 2 | -87.776 | -3.6705E-02 | 1.2844E-01 | -2.1753E-01 | 2.8999E-01 | -2.8373E-01 | 1.9128E-01 | -8.2735E-02 | 2.0471E-02 | -2.1775E-03 |
| 3 | 21.3167 | -8.8908E-02 | 1.7339E-01 | -1.7933E-01 | 7.6863E-02 | 1.1285E-01 | -2.4429E-01 | 2.0484E-01 | -8.516E-02 | 1.4376E-02 |
| 4 | 0.6433 | -6.5448E-02 | 2.1783E-01 | -5.5997E-01 | 1.7314E+00 | -3.7716E+00 | 5.3596E+00 | -4.7019E+00 | 2.3069E+00 | -4.8379E-01 |
| 5 | 29.9566 | 1.4436E-03 | -2.0642E-03 | 2.391E-01 | -7.0846E-01 | 1.2303E+00 | -1.3252E+00 | 8.5873E-01 | -3.0572E-01 | 4.5641E-02 |
| 6 | 7.0259 | 1.2345E-02 | 6.5135E-02 | -1.9712E-01 | 5.6888E-01 | -1.0678E+00 | 1.2509E+00 | -8.8995E-01 | 3.505E-01 | -5.8637E-02 |
| 7 | -61.8388 | -1.1946E-02 | -3.2025E-02 | 3.2834E-02 | -3.137E-02 | 1.9821E-02 | -8.0807E-03 | 1.9573E-03 | -2.3899E-04 | 1.0458E-05 |
| 8 | -1.7109 | 2.3045E-02 | -8.3552E-02 | 8.1373E-02 | -4.8232E-02 | 1.8161E-02 | -4.4688E-03 | 6.9131E-04 | -5.892E-05 | 2.0142E-06 |
| 9 | -0.04 | -2.1712E-02 | -1.9177E-02 | 5.1266E-02 | -3.5091E-02 | 1.2697E-02 | -2.7202E-03 | 3.4693E-04 | -2.4375E-05 | 7.264E-07 |
| 10 | 26.7262 | -6.8065E-02 | 5.1696E-02 | -2.4561E-02 | 7.477E-03 | -1.4506E-03 | 1.59E-04 | -6.3768E-06 | -3.6895E-07 | 3.359E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.132 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.4 %
  short (7.375 instead of 7.48 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 7.483 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.375 mm and the patent prints 7.48. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
