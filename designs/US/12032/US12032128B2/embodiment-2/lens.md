# Miniature camera lens, 8 elements, 7.741 mm, f/2.4

- lens: US12032128B2/embodiment-2
- source: US12032128B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.741
- f_number: 2.4
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 7.741 mm at f/2.4, with a half field of
21.2 degrees.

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
- Half field: 21.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop in the patent, stop |
| 2 | 2.716 | 0.877 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -9.009 | 0.05 | air | 2 in the patent, asphere |
| 4 | 60.197 | 0.362 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -31.349 | 0.086 | air | 4 in the patent, asphere |
| 6 | -11.414 | 0.369 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -14.431 | 0.07 | air | 6 in the patent, asphere |
| 8 | -3.805 | 0.3 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 7.758 | 0.122 | air | 8 in the patent, asphere |
| 10 | 2.213 | 0.765 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 2.019 | 1.449 | air | 10 in the patent, asphere |
| 12 | -15.32 | 0.786 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -3.409 | 0.159 | air | 12 in the patent, asphere |
| 14 | -3.074 | 0.528 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -2.833 | 0.593 | air | 14 in the patent, asphere |
| 16 | 20.22 | 0.3 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 3.036 | 0.3 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.781 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26973 | -7.9326E-04 | 1.8584E-04 | -2.1909E-04 | -3.5328E-05 | 7.1131E-05 | 1.388E-05 | -3.0216E-05 |
| 3 | -60.517 | 1.5852E-02 | -2.8457E-02 | 3.4554E-02 | -2.5264E-02 | 1.2414E-02 | -4.2019E-03 | 9.6707E-04 |
| 4 | -71.227 | 2.4466E-02 | -4.3392E-02 | 3.754E-02 | -1.8123E-02 | 3.699E-03 | 1.9567E-04 | -1.2218E-04 |
| 5 | 99 | 3.5987E-02 | -8.6748E-02 | 9.6676E-02 | -6.2485E-02 | 2.1909E-02 | -2.2919E-03 | -1.0696E-03 |
| 6 | -99 | 1.765E-02 | -1.0037E-01 | 1.8725E-01 | -1.9343E-01 | 1.2984E-01 | -5.7525E-02 | 1.6372E-02 |
| 7 | 48.384 | -2.9454E-02 | -6.2781E-02 | 1.9108E-01 | -2.4942E-01 | 2.0684E-01 | -1.136E-01 | 4.0013E-02 |
| 8 | -14.1 | 9.0275E-02 | -1.1948E-01 | 1.3989E-01 | -1.2152E-01 | 7.9761E-02 | -3.8986E-02 | 1.3208E-02 |
| 9 | 31.394 | 3.2793E-02 | 1.1443E-01 | -2.9664E-01 | 4.9593E-01 | -5.616E-01 | 4.2892E-01 | -2.1157E-01 |
| 10 | -12.44 | 1.3857E-02 | 5.5367E-02 | -1.2927E-01 | 2.2785E-01 | -2.6443E-01 | 2.0148E-01 | -9.6825E-02 |
| 11 | -7.1393 | 8.1694E-02 | -5.4441E-02 | 5.7842E-02 | -5.5965E-02 | 4.8524E-02 | -3.4079E-02 | 1.7547E-02 |
| 12 | 62.917 | 1.2275E-03 | -1.5469E-02 | 2.4578E-02 | -2.4438E-02 | 1.5323E-02 | -6.1444E-03 | 1.5401E-03 |
| 13 | -1.7276 | 1.1384E-01 | -2.0085E-01 | 2.0713E-01 | -1.4013E-01 | 6.2584E-02 | -1.8311E-02 | 3.3665E-03 |
| 14 | -21.848 | 7.9128E-02 | -1.7899E-01 | 1.7397E-01 | -1.0648E-01 | 4.1703E-02 | -1.0295E-02 | 1.5E-03 |
| 15 | -1.2843 | 8.2447E-02 | -1.0124E-01 | 7.2518E-02 | -3.594E-02 | 1.2131E-02 | -2.7332E-03 | 3.9061E-04 |
| 16 | -97.551 | -4.0074E-02 | -4.1306E-03 | 8.0412E-03 | -2.9333E-03 | 5.9045E-04 | -7.2237E-05 | 5.2935E-06 |
| 17 | -15.308 | -3.1991E-02 | 1.4504E-03 | 2.0602E-03 | -7.838E-04 | 1.44E-04 | -1.4745E-05 | 7.8009E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.1515E-05 | -1.2691E-06 |
| 3 | -1.337E-04 | 8.0233E-06 |
| 4 | -2.5482E-05 | 7.8174E-06 |
| 5 | 3.8907E-04 | -3.7969E-05 |
| 6 | -2.7415E-03 | 2.0819E-04 |
| 7 | -8.1751E-03 | 7.3803E-04 |
| 8 | -2.705E-03 | 2.5049E-04 |
| 9 | 6.0722E-02 | -7.7092E-03 |
| 10 | 2.6565E-02 | -3.161E-03 |
| 11 | -5.6761E-03 | 8.5077E-04 |
| 12 | -2.1969E-04 | 1.3579E-05 |
| 13 | -3.5145E-04 | 1.5826E-05 |
| 14 | -1.1157E-04 | 2.9297E-06 |
| 15 | -3.2079E-05 | 1.1737E-06 |
| 16 | -2.1134E-07 | 3.4472E-09 |
| 17 | -1.2404E-08 | -3.6103E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.741 | mm | 0.031 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
