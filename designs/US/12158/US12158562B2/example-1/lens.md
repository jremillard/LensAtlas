# Miniature camera lens, 6 elements, 6.66 mm, f/1.88

- lens: US12158562B2/example-1
- source: US12158562B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.66
- f_number: 1.88
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 6.66 mm at f/1.88, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7053 | air | stop |
| 2 | 2.5206 | 0.9859 | 1.535 / 55.69 | element 1, asphere |
| 3 | 9.6455 | 0.0781 | air | asphere |
| 4 | 8.2886 | 0.3091 | 1.671 / 19.24 | element 2, asphere |
| 5 | 4.9528 | 0.5817 | air | asphere |
| 6 | 20.881 | 0.5752 | 1.614 / 25.59 | element 3, asphere |
| 7 | 33.5986 | 0.4065 | air | asphere |
| 8 | infinity | 0.3902 | 1.671 / 19.24 | asphere |
| 9 | infinity | 0.2027 | air | asphere |
| 10 | -17.4616 | 0.5892 | 1.535 / 55.69 | element 4, asphere |
| 11 | 67.6277 | 0.3929 | air | asphere |
| 12 | 2.9222 | 0.6341 | 1.535 / 55.69 | element 5, asphere |
| 13 | 12.6537 | 0.7929 | air | asphere |
| 14 | -1936.774 | 0.7421 | 1.535 / 55.69 | element 6, asphere |
| 15 | 2.7652 | 0.5 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.5354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.06825494 | -3.666225E-03 | 1.293219E-02 | -1.648789E-02 | 1.293742E-02 | -6.473512E-03 | 2.107314E-03 | -4.346256E-04 |
| 3 | 3.70102 | -2.982146E-02 | 1.47601E-02 | 2.313426E-03 | -6.895891E-03 | 4.02868E-03 | -1.238069E-03 | 2.201965E-04 |
| 4 | 5.366851 | -4.689576E-02 | 4.052261E-02 | -2.710583E-02 | 2.009036E-02 | -1.310357E-02 | 5.933147E-03 | -1.646974E-03 |
| 5 | -16.0925 | -1.279322E-03 | 9.250885E-03 | 1.340434E-02 | -3.718059E-02 | 4.420092E-02 | -3.002339E-02 | 1.201477E-02 |
| 6 | 0 | -1.423798E-02 | -1.355486E-02 | 1.30679E-02 | 3.382566E-04 | -1.329402E-02 | 1.248362E-02 | -5.394638E-03 |
| 7 | 0 | -2.414228E-02 | 1.954532E-02 | -4.250797E-02 | 4.547569E-02 | -2.839978E-02 | 1.028925E-02 | -2.017208E-03 |
| 8 | -1.097418 | 1.658572E-02 | -8.157106E-02 | 9.471036E-02 | -7.354169E-02 | 3.830973E-02 | -1.336957E-02 | 2.986841E-03 |
| 9 | -0.9216925 | 3.650677E-02 | -6.650039E-02 | 4.541327E-02 | -1.973301E-02 | 5.601128E-03 | -1.000956E-03 | 1.044017E-04 |
| 10 | 20.21054 | 1.159064E-02 | -2.243617E-02 | 1.009628E-02 | -2.253857E-03 | 2.970727E-04 | -2.401095E-05 | 1.16651E-06 |
| 11 | -68.60556 | -6.983476E-02 | 2.172579E-02 | -6.118834E-03 | 1.680203E-03 | -3.068018E-04 | 3.356234E-05 | -2.138193E-06 |
| 12 | -1.015902 | -2.702225E-02 | 1.737395E-03 | -1.082135E-03 | 2.473872E-04 | -2.463149E-05 | 1.268286E-06 | -3.39302E-08 |
| 13 | -11.7168 | 3.348888E-02 | -1.382476E-02 | 2.419161E-03 | -2.592724E-04 | 1.813202E-05 | -8.040452E-07 | 2.025767E-08 |
| 14 | 0 | -6.818329E-02 | 2.166775E-02 | -3.801811E-03 | 4.257388E-04 | -3.142442E-05 | 1.523783E-06 | -4.674695E-08 |
| 15 | -8.069369 | -3.550945E-02 | 9.528515E-03 | -1.728545E-03 | 2.036269E-04 | -1.560183E-05 | 7.657107E-07 | -2.305673E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.17398E-05 | -2.758615E-06 |
| 3 | -2.208735E-05 | 1.011887E-06 |
| 4 | 2.529019E-04 | -1.641826E-05 |
| 5 | -2.637199E-03 | 2.486972E-04 |
| 6 | 1.156903E-03 | -9.651455E-05 |
| 7 | 1.657829E-04 | 5.743535E-07 |
| 8 | -3.843074E-04 | 2.133908E-05 |
| 9 | -5.426541E-06 | 8.916627E-08 |
| 10 | -3.156313E-08 | 3.760948E-10 |
| 11 | 7.345281E-08 | -1.055786E-09 |
| 12 | 4.094583E-10 | -1.33154E-12 |
| 13 | -2.137395E-10 | -1.843651E-13 |
| 14 | 8.224591E-10 | -6.315137E-12 |
| 15 | 3.861347E-10 | -2.745491E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.66 | mm | 0.0266 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 6.13 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
