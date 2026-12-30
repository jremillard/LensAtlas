# Miniature camera lens, 7 elements, 1.98 mm

- lens: US11940600B2/example-3
- source: US11940600B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.9869 | 0.3633 | 1.54 / 55.9 | element 1, asphere |
| 2 | 10.6286 | 0.1793 | air | asphere |
| 3 | 1.5894 | 0.456 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.346 | 0.1914 | air | asphere |
| 5 | infinity | 0.024 | air | stop in the patent, stop |
| 6 | 2.9032 | 0.7562 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.8209 | 0.0552 | air | 6 in the patent, asphere |
| 8 | -4.3912 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -50 | 0.047 | air | 8 in the patent, asphere |
| 10 | -5.183 | 0.2693 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -5.9796 | 0.06 | air | 10 in the patent, asphere |
| 12 | -7.8248 | 0.561 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.3056 | 0.1524 | air | 12 in the patent, asphere |
| 14 | 1.0044 | 0.4181 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6445 | 0.5362 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5268 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.9266 | 2.7658E-01 | -3.2617E-01 | 2.8764E-01 | -1.7638E-01 | 6.9181E-02 | -1.5568E-02 | 1.5116E-03 |
| 2 | -5.7858 | 9.0502E-01 | -1.4476E+00 | 2.0548E+00 | -2.103E+00 | 1.2957E+00 | -5.9751E-01 | 1.8188E-01 |
| 3 | 1.7748 | 2.0015E-01 | -5.7328E-01 | 8.7122E-01 | -3.7176E-01 | -1.489E+00 | 2.2984E+00 | -1.1146E+00 |
| 4 | 5.9324 | 1.7228E-01 | 6.5664E-02 | -1.7065E+00 | 2.2706E+01 | -1.0943E+02 | 2.5292E+02 | -2.2046E+02 |
| 6 | 1.6584 | 7.1806E-02 | -6.4812E-01 | 1.0255E+01 | -1.0382E+02 | 6.0617E+02 | -2.0906E+03 | 3.9511E+03 |
| 7 | 0 | -7.2069E-01 | 3.4771E+00 | -2.1355E+01 | 8.3961E+01 | -2.1129E+02 | 3.3637E+02 | -3.0277E+02 |
| 8 | 12.8922 | -1.1088E+00 | 5.6127E+00 | -3.8777E+01 | 1.7598E+02 | -5.3498E+02 | 1.0853E+03 | -1.3806E+03 |
| 9 | 99 | -8.2444E-01 | 6.5687E+00 | -3.8455E+01 | 1.3286E+02 | -2.8161E+02 | 3.7064E+02 | -2.9154E+02 |
| 10 | -95.1221 | -5.3862E-01 | 6.8378E+00 | -4.1168E+01 | 1.402E+02 | -2.922E+02 | 3.8139E+02 | -3.0457E+02 |
| 11 | 0 | -5.2492E-02 | 1.3169E+00 | -7.4091E+00 | 2.1474E+01 | -3.6778E+01 | 3.8506E+01 | -2.4316E+01 |
| 12 | -32.8574 | -2.5667E-02 | 3.5145E-01 | -2.4985E+00 | 8.431E+00 | -1.5417E+01 | 1.6391E+01 | -1.0125E+01 |
| 13 | -0.2371 | -3.7907E-01 | 1.9507E+00 | -5.4068E+00 | 1.0447E+01 | -1.3183E+01 | 1.0713E+01 | -5.3665E+00 |
| 14 | -7.3883 | -3.8418E-01 | 5.1483E-01 | -7.5228E-01 | 8.7309E-01 | -7.3622E-01 | 4.1007E-01 | -1.4015E-01 |
| 15 | -3.1204 | -2.3637E-01 | 2.3545E-01 | -1.7895E-01 | 9.6042E-02 | -3.568E-02 | 8.9241E-03 | -1.4268E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -3.4142E+03 | 6.3718E+02 |
| 7 | 1.0735E+02 | 1.2649E+01 |
| 8 | 9.8543E+02 | -2.9905E+02 |
| 9 | 1.2335E+02 | -2.0961E+01 |
| 10 | 1.3636E+02 | -2.6305E+01 |
| 11 | 8.5934E+00 | -1.3273E+00 |
| 12 | 3.3676E+00 | -4.6767E-01 |
| 13 | 1.4952E+00 | -1.7625E-01 |
| 14 | 2.6836E-02 | -2.2387E-03 |
| 15 | 1.311E-04 | -5.2495E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.09 | mm | 0.0247 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 6.19 | mm | 0.0495 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.17 | mm | 0.0174 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.24 | mm | 0.0579 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -80.92 | mm | 0.647 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.79 | mm | 0.0223 | printed | lens table of Example 3 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.64 | mm | 0.0451 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.9661),
  `f_element6` (calculated 2.7648). The patent means something else, or the number was misread.
