# Miniature camera lens, 7 elements, 4.84 mm, f/1.89

- lens: US12105260B2/example-7
- source: US12105260B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.89
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 4.84 mm at f/1.89, with a
half field of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.479 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9453 | 0.5648 | 1.55 / 56.11 | element 1, asphere |
| 2 | 4.2509 | 0.3134 | air | asphere |
| 3 | 4.8909 | 0.24 | 1.67 / 20.37 | element 2, asphere |
| 4 | 3.9082 | 0.1466 | air | asphere |
| 5 | 40.5105 | 0.3481 | 1.55 / 56.11 | element 3, asphere |
| 6 | -31.1573 | 0.2432 | air | asphere |
| 7 | 18.906 | 0.4443 | 1.68 / 19.25 | element 4, asphere |
| 8 | 19.5948 | 0.4486 | air | asphere |
| 9 | -12.0569 | 0.45 | 1.61 / 28.31 | element 5, asphere |
| 10 | -3.2899 | 0.1 | air | asphere |
| 11 | 3.7224 | 0.4107 | 1.67 / 20.37 | element 6, asphere |
| 12 | 3.2867 | 0.9894 | air | asphere |
| 13 | -4.9568 | 0.3798 | 1.62 / 25.92 | element 7, asphere |
| 14 | 6.0704 | 0.1911 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2353 | -9.3729E-03 | 2.781E-02 | -8.4339E-02 | 1.3604E-01 | -1.2044E-01 | 5.0103E-02 | 1.1294E-04 |
| 2 | 0.3117 | -1.5521E-02 | -4.7637E-02 | 1.8647E-01 | -4.3552E-01 | 6.2633E-01 | -5.5078E-01 | 2.8871E-01 |
| 3 | 5.6245 | -8.9905E-02 | 1.917E-02 | -1.509E-01 | 4.2462E-01 | -6.129E-01 | 5.6408E-01 | -3.3306E-01 |
| 4 | 6.2257 | -4.8762E-02 | -3.8302E-02 | 1.0766E-01 | -2.8954E-01 | 5.5455E-01 | -6.0881E-01 | 3.7961E-01 |
| 5 | 72.617 | 3.5598E-02 | 3.6573E-02 | -1.3697E-01 | 2.6977E-01 | -3.7991E-01 | 3.6176E-01 | -2.1367E-01 |
| 6 | 80 | -2.8794E-02 | 7.4709E-02 | -1.4524E-01 | 2.4545E-01 | -3.2356E-01 | 2.8359E-01 | -1.5499E-01 |
| 7 | -80 | -9.6145E-02 | 7.0495E-02 | -2.1547E-01 | 5.5206E-01 | -8.7355E-01 | 8.3746E-01 | -4.8101E-01 |
| 8 | -80 | -6.0118E-02 | -3.7215E-02 | 1.1292E-01 | -1.6058E-01 | 1.4596E-01 | -8.5589E-02 | 3.1124E-02 |
| 9 | 32.7276 | 2.5178E-02 | -3.8244E-02 | 5.5954E-02 | -5.6662E-02 | 3.4974E-02 | -1.3505E-02 | 3.1702E-03 |
| 10 | -6.5301 | 1.6782E-02 | -4.8524E-03 | 1.2993E-02 | -1.3079E-02 | 6.4849E-03 | -1.9306E-03 | 3.5252E-04 |
| 11 | 0.5491 | -1.4546E-02 | -2.0648E-02 | 1.0008E-02 | -2.5989E-03 | 3.6867E-04 | -1.2848E-05 | -3.9857E-06 |
| 12 | -1.5127 | 3.2902E-04 | -2.9014E-02 | 1.4984E-02 | -4.5673E-03 | 9.0781E-04 | -1.1558E-04 | 9.0294E-06 |
| 13 | -0.2128 | 7.1021E-03 | -2.2151E-02 | 8.317E-03 | -1.2203E-03 | 5.8204E-05 | 5.4295E-06 | -9.088E-07 |
| 14 | -7.3156 | -1.6324E-02 | -4.8598E-03 | 1.5722E-03 | -1.5265E-04 | 5.5032E-06 | -3.953E-07 | 7.7808E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.2832E-03 | 1.787E-03 |
| 2 | -8.2438E-02 | 9.8371E-03 |
| 3 | 1.1361E-01 | -1.696E-02 |
| 4 | -1.2644E-01 | 1.7269E-02 |
| 5 | 7.2095E-02 | -1.0694E-02 |
| 6 | 4.836E-02 | -6.2185E-03 |
| 7 | 1.5246E-01 | -2.0505E-02 |
| 8 | -6.2953E-03 | 5.339E-04 |
| 9 | -4.1132E-04 | 2.2615E-05 |
| 10 | -3.6485E-05 | 1.6401E-06 |
| 11 | 5.7053E-07 | -2.3774E-08 |
| 12 | -3.9385E-07 | 7.3483E-09 |
| 13 | 4.8456E-08 | -9.4583E-10 |
| 14 | -5.6411E-09 | 1.3402E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.79513). The
  patent means something else, or the number was misread.
