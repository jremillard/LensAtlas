# Wide-angle lens, 6 elements, 3.12 mm, f/2.27

- lens: US9841582B2/example-5
- source: US9841582B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.27
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 7 aspheric surfaces. The focal length is 3.12 mm at f/2.27, with a half field of
61.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5725 | 1.6009 | 1.755 / 52.32 | element 1 |
| 2 | 3.7517 | 2.0204 | air |  |
| 3 | -8.578 | 0.76 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 7.2107 | 0.8682 | air | asphere |
| 5 | 12.93 | 4.1751 | 1.717 / 47.93 | element 3 |
| 6 | -5.0773 | 0.1712 | air |  |
| 7 | infinity | 1.0024 | air | stop |
| 8 | 4.5078 | 1.1034 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 1.9478 | 3.1561 | 1.53409 / 55.87 | element 5, asphere |
| 10 | -5.7939 | 0.3126 | air | asphere |
| 11 | -8.3207 | 0.8 | 1.6336 / 23.61 | element 6, asphere |
| 12 | 852.8847 | 3.3603 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -9.9111457 | -4.8839225E-16 | 3.7462402E-02 | -8.0450814E-02 | 8.4969932E-02 | -4.6184663E-02 | 1.1266782E-02 | 5.2154292E-04 |
| 4 | -1.75961614 | -3.1856135E-15 | 5.7526654E-02 | -1.4552928E-01 | 2.2243911E-01 | -1.9873186E-01 | 1.1176694E-01 | -3.5535082E-02 |
| 8 | -2.3199758 | -7.7352523E-17 | 1.4482812E-03 | -3.6637928E-03 | 1.3350504E-02 | -1.6861527E-02 | 9.2618371E-03 | -4.5056496E-04 |
| 9 | -2.0705994 | -7.2029523E-16 | 3.6232975E-02 | -7.4921733E-02 | 5.1983981E-02 | 4.4130246E-02 | -8.3298211E-02 | 3.7240451E-02 |
| 10 | -0.75534087 | 3.6829664E-15 | -9.3270349E-02 | 2.4761637E-01 | -4.2588293E-01 | 4.3280722E-01 | -2.2803435E-01 | 2.2318007E-02 |
| 11 | -8.9263603 | 1.5594074E-18 | -7.4027575E-02 | 7.2899849E-03 | 1.7951186E-02 | 3.3076334E-03 | -8.2058118E-03 | -1.7281133E-03 |
| 12 | -9.9894756 | -5.4129126E-18 | -1.4688124E-02 | -3.8816004E-02 | 1.9013422E-02 | 3.0791161E-02 | -1.9417264E-02 | -1.0265501E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.8892217E-04 | 1.9530605E-04 | 5.1787958E-06 | -7.3360482E-06 | 9.3480675E-07 | 3.5374393E-08 | -2.087363E-08 |
| 4 | 6.342999E-04 | 4.7782602E-03 | -1.7685235E-03 | 7.2293092E-05 | 1.003898E-04 | -2.2365252E-05 | 4.6977704E-07 |
| 8 | -1.7710992E-03 | 6.3319532E-04 | 5.3008194E-05 | -7.561367E-05 | 1.1285498E-05 | 2.9954486E-06 | -1.037965E-06 |
| 9 | 5.2191572E-03 | -9.7730428E-03 | 3.0037779E-03 | 1.6212359E-04 | -4.5991237E-04 | 1.2512617E-04 | 1.5412488E-05 |
| 10 | 4.1660828E-02 | -2.0333189E-02 | 8.0785537E-04 | 1.82688E-03 | -4.733656E-04 | -6.9122347E-06 | 2.3584283E-05 |
| 11 | 4.8164589E-03 | 3.5577565E-04 | -1.625437E-03 | -2.6482754E-05 | 3.1196644E-04 | -2.1282906E-06 | -3.4696534E-05 |
| 12 | 9.160465E-03 | 1.8342233E-03 | -2.3996707E-03 | -1.7136155E-04 | 3.8175009E-04 | 5.8833239E-06 | -3.7065268E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.6701934E-09 | 7.9812047E-11 | -1.8611545E-11 | 7.6272389E-13 |
| 4 | 4.0191453E-07 | -7.8805252E-08 | 1.0648555E-08 | -7.183794E-10 |
| 8 | 2.2268515E-09 | 2.8572214E-08 | -1.7842665E-09 | -1.6046384E-10 |
| 9 | -1.1592856E-05 | 7.1384527E-07 | 3.1036564E-07 | -3.9345207E-08 |
| 10 | -4.5137561E-06 | 5.2720678E-09 | 1.2488219E-07 | -1.3624605E-08 |
| 11 | 4.5680966E-07 | 2.0924296E-06 | -2.011362E-08 | -5.2996685E-08 |
| 12 | 1.9941758E-07 | 2.0307937E-06 | -1.5130267E-08 | -4.8210685E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
