# Miniature camera lens, 4 elements, 5.34 mm, f/3.2

- lens: US8514503B2/example-4
- source: US8514503B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.34
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 5.34
mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.02 | 1.171 | 1.542 / 62.9 | element 1, asphere |
| 3 | 25.164 | 0.85 | air | asphere |
| 4 | -1.756 | 0.601 | 1.606 / 26.92 | element 2, asphere |
| 5 | -7.591 | 0.104 | air | asphere |
| 6 | 5.004 | 0.997 | 1.51 / 55.95 | element 3, asphere |
| 7 | -31.054 | 0.16 | air | asphere |
| 8 | 2.016 | 0.89 | 1.51 / 55.95 | element 4, asphere |
| 9 | 1.717 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.14 |  |
| 11 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1.136041 | -3.469813E-03 | -3.579045E-03 | -4.055525E-02 | 2.301843E-02 | 9.422175E-03 | -1.028211E-02 | -2.736041E-02 | 1.515436E-02 |
| 3 | -11.013252 | -5.423059E-03 | -1.363297E-02 | 1.517046E-03 | -2.236162E-02 | -2.604675E-03 | 1.262554E-02 | -7.996985E-03 | -6.315378E-03 |
| 4 | 0.81891161 | -1.123463E-02 | -7.043483E-02 | 1.112749E-01 | -6.378169E-03 | -4.26819E-02 | 5.795748E-03 | 4.614392E-02 | -3.887421E-02 |
| 5 | 1.8087294 | -9.865248E-02 | -8.980061E-02 | 1.375397E-01 | 7.528984E-03 | -2.898382E-02 | -5.101127E-03 | 8.179798E-03 | -7.235936E-04 |
| 6 | -51.032562 | -1.160506E-01 | 7.50999E-02 | 7.681977E-03 | -1.109864E-02 | -9.9033E-03 | 8.096343E-04 | 3.973495E-03 | -1.243726E-03 |
| 7 | 9.0137761 | -6.484055E-03 | -1.328345E-02 | -2.400589E-03 | 9.031684E-04 | -1.037525E-03 | -4.997504E-04 | 4.010402E-04 | -4.682458E-05 |
| 8 | -9.6085133 | 2.122719E-02 | -6.289173E-02 | -4.451049E-03 | 2.978932E-03 | 2.757855E-03 | -5.689873E-04 | -8.674693E-05 | 3.195179E-05 |
| 9 | -6.2512762 | 3.789786E-02 | -8.028451E-02 | 2.78058E-02 | -3.630846E-03 | -1.229488E-03 | 4.548244E-04 | 8.124924E-05 | -4.123905E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
