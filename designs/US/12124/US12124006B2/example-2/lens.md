# Miniature camera lens, 6 elements, 2.28 mm

- lens: US12124006B2/example-2
- source: US12124006B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.28
- f_number: 2.21
- half_field_deg: 66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1511 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.9962 | 0.3641 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.1089 | 0.8266 | air | asphere |
| 3 | 2.7886 | 0.28 | 1.62 / 25.9 | element 2, asphere |
| 4 | 6.7441 | 0.1793 | air | asphere |
| 5 | 5.6475 | 0.6628 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.9074 | 0.3661 | air | asphere |
| 7 | -39.9687 | 0.28 | 1.67 / 19.2 | element 4, asphere |
| 8 | 3.8128 | 0.1 | air | asphere |
| 9 | 140.0905 | 1.5871 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.9066 | 0.03 | air | asphere |
| 11 | 1.726 | 0.5 | 1.65 / 21.5 | element 6, asphere |
| 12 | 0.7292 | 0.7049 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.5648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 1.3053E-01 | -8.2904E-02 | 4.0334E-02 | -1.42E-02 | 3.4605E-03 | -5.666E-04 | 5.9426E-05 |
| 2 | -1 | 2.0359E-01 | -7.3308E-02 | -5.1449E-02 | 1.1765E-01 | -9.7312E-02 | 4.2284E-02 | -1.0206E-02 |
| 3 | -6.5664 | -1.9366E-02 | -3.9113E-02 | -2.6101E-01 | 8.1552E-01 | -1.689E+00 | 2.3788E+00 | -1.9536E+00 |
| 4 | -36.6688 | -2.4776E-03 | -1.1831E-01 | 3.6879E-01 | -1.5315E+00 | 4.2764E+00 | -6.8273E+00 | 6.4964E+00 |
| 5 | 9.0356 | 1.3456E-02 | -7.3764E-02 | 8.0322E-01 | -4.9028E+00 | 1.665E+01 | -3.248E+01 | 3.3557E+01 |
| 6 | 0.2694 | -1.0039E-01 | -5.2865E-02 | 4.6139E-01 | -2.5347E+00 | 7.2443E+00 | -1.2404E+01 | 1.2527E+01 |
| 7 | 34.7425 | -3.6156E-01 | 2.4916E-01 | -5.8963E-01 | 8.6731E-01 | -1.171E+00 | 1.1514E+00 | -7.1599E-01 |
| 8 | -24.6884 | -2.3514E-01 | 2.3998E-01 | -2.3127E-01 | 1.7896E-01 | -1.038E-01 | 4.1598E-02 | -9.2823E-03 |
| 9 | -90 | -4.7165E-02 | -2.8708E-02 | 1.8589E-01 | -2.696E-01 | 2.1198E-01 | -1.0201E-01 | 3.0112E-02 |
| 10 | -1.4265 | 1.7016E-01 | -2.5492E-01 | 2.26E-01 | -1.4357E-01 | 6.4033E-02 | -1.8499E-02 | 3.1985E-03 |
| 11 | -14.5862 | 1.9827E-02 | -5.0961E-02 | 2.8064E-02 | -8.4312E-03 | 1.4816E-03 | -1.4734E-04 | 6.7219E-06 |
| 12 | -4.2299 | -1.9569E-02 | -5.9267E-03 | 4.8249E-03 | -1.4489E-03 | 2.4669E-04 | -2.5778E-05 | 1.6407E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.61E-06 | 9.6683E-08 |
| 2 | 1.3021E-03 | -6.8823E-05 |
| 3 | 8.4392E-01 | -1.4952E-01 |
| 4 | -3.4333E+00 | 7.8616E-01 |
| 5 | -1.4279E+01 | 0 |
| 6 | -6.8639E+00 | 1.5441E+00 |
| 7 | 2.0785E-01 | 0 |
| 8 | 8.076E-04 | 0 |
| 9 | -5.0122E-03 | 3.6027E-04 |
| 10 | -2.9328E-04 | 1.0647E-05 |
| 11 | 2.2451E-08 | -9.3918E-09 |
| 12 | -5.8518E-08 | 8.9764E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.0741 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.22298). The
  patent means something else, or the number was misread.
- Focal length: the table gives 2.223 mm and the patent prints 2.28. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
