# Miniature camera lens, 6 elements, 2.72 mm

- lens: US11982792B2/example-6
- source: US11982792B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.72 mm.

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
| 1 | infinity | 0.0318 | air | 0 in the patent, stop |
| 2 | -27.8006 | 0.235 | 1.62 / 23.5 | 1 in the patent, element 1, asphere |
| 3 | -5.8486 | 0.03 | air | 2 in the patent, asphere |
| 4 | 34.8228 | 0.4945 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -1.3161 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.5581 | 0.2313 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 1.329 | 0.308 | air | 6 in the patent, asphere |
| 8 | -5.8249 | 0.3292 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -10.8068 | 0.1651 | air | 8 in the patent, asphere |
| 10 | -1.3726 | 0.54 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -1.8036 | 0.0498 | air | 10 in the patent, asphere |
| 12 | 0.7521 | 0.6564 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 0.7821 | 0.5311 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5576 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3119E-01 | -8.7181E-02 | -7.3833E-02 | 2.0763E+01 | -2.4471E+02 | 1.4085E+03 | -4.4298E+03 |
| 3 | 0 | -4.0015E-01 | 2.7647E-01 | 1.0408E+01 | -1.2405E+02 | 8.5238E+02 | -3.5912E+03 | 9.0947E+03 |
| 4 | 0 | -2.7732E-01 | 7.0068E-01 | -1.2239E+00 | 7.3139E+00 | -4.8862E+01 | 1.7224E+02 | -3.1206E+02 |
| 5 | 0 | 5.0994E-01 | -5.9587E+00 | 4.048E+01 | -1.9561E+02 | 6.6375E+02 | -1.5661E+03 | 2.4958E+03 |
| 6 | 0 | 6.909E-02 | -4.063E+00 | 2.5996E+01 | -1.1931E+02 | 4.0523E+02 | -1.0134E+03 | 1.833E+03 |
| 7 | 0 | -3.5952E-01 | 3.4893E-01 | -1.7417E+00 | 8.308E+00 | -2.5343E+01 | 5.1952E+01 | -7.5166E+01 |
| 8 | 0 | 1.142E-01 | -3.1608E+00 | 2.3266E+01 | -9.8963E+01 | 2.8112E+02 | -5.6043E+02 | 8.0537E+02 |
| 9 | 0 | 8.272E-01 | -7.0587E+00 | 3.1945E+01 | -1.1157E+02 | 3.4491E+02 | -9.1799E+02 | 1.931E+03 |
| 10 | 0 | 2.1385E+00 | -1.2245E+01 | 5.6387E+01 | -2.3254E+02 | 7.9427E+02 | -2.0429E+03 | 3.8272E+03 |
| 11 | -0.0051 | -4.5694E-01 | 9.5683E-01 | -7.2141E-02 | -1.1424E+01 | 4.6951E+01 | -9.8131E+01 | 1.2705E+02 |
| 12 | -1 | -1.2635E+00 | 3.0615E+00 | -8.228E+00 | 1.6538E+01 | -2.2878E+01 | 2.2084E+01 | -1.5219E+01 |
| 13 | -1 | -5.4987E-01 | 3.8108E-01 | -2.8248E-01 | 3.1687E-01 | -3.3429E-01 | 2.4349E-01 | -1.2007E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.3378E+03 | -5.0336E+03 |
| 3 | -1.2628E+04 | 7.3672E+03 |
| 4 | 2.8166E+02 | -9.7673E+01 |
| 5 | -2.5332E+03 | 1.4563E+03 |
| 6 | -2.3273E+03 | 1.9901E+03 |
| 7 | 7.8401E+01 | -5.8356E+01 |
| 8 | -8.4153E+02 | 6.3262E+02 |
| 9 | -3.0415E+03 | 3.4958E+03 |
| 10 | -5.1976E+03 | 5.1049E+03 |
| 11 | -1.0749E+02 | 5.8492E+01 |
| 12 | 7.5978E+00 | -2.7567E+00 |
| 13 | 4.1081E-02 | -9.908E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.70546). The
  patent means something else, or the number was misread.
