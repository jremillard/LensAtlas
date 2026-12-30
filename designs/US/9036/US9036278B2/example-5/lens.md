# Miniature camera lens, 4 elements, 1.16 mm

- lens: US9036278B2/example-5
- source: US9036278B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging device".
It has 4 elements and 6 aspheric surfaces. The focal length is 1.16 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0207 | 1.4234 | 1.755 / 52.3 | element 1 |
| 2 | 4.5909 | 2.3833 | air |  |
| 3 | 6.2473 | 1.05 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 0.9751 | 0.9405 | air | asphere |
| 5 | 2.0638 | 2.2114 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 74.0465 | 0.2382 | air | asphere |
| 7 | infinity | 0.3497 | air | stop |
| 8 | -57.6314 | 1.6222 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -1.1976 | 0.1324 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.0267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 7.6624890E-03 | -8.0966037E-03 | -3.5823215E-04 | 7.9657722E-05 | 3.1995629E-05 | 6.7910569E-06 | 5.7843900E-07 |
| 4 | -1 | 6.0524431E-02 | -3.5629737E-02 | 1.2930807E-02 | 1.0242090E-02 | 1.1420452E-03 | -1.1085655E-03 | -8.8731349E-04 |
| 5 | -1 | -3.1263508E-02 | 6.7112598E-02 | -1.5990540E-02 | -1.1189915E-04 | 3.8027565E-03 | 1.5624927E-03 | -8.4499718E-06 |
| 6 | -1 | 2.6061875E-02 | -5.7974699E-02 | 7.5230168E-02 | 1.2911313E-01 | 6.2069221E-03 | -1.2489403E-01 | -5.6986103E-02 |
| 8 | -0.999997631 | -3.4846052E-02 | -7.0057188E-02 | -2.7371926E-01 | 1.1716935E+00 | -9.4435994E-01 | -1.1810022E+00 | -1.3557646E-01 |
| 9 | -1 | -7.1390276E-02 | 8.9616114E-02 | -7.7301441E-02 | -1.4068471E-02 | 2.1243300E-02 | 9.8405226E-03 | -2.1562917E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.4862589E-07 | -9.0362838E-08 | -3.1021938E-08 | -6.6529205E-09 | -6.8956263E-10 | 3.3733840E-10 | 2.8039932E-10 |
| 4 | -4.7894484E-04 | -1.9264718E-04 | -3.2480383E-05 | 4.6924958E-05 | -6.1350390E-06 | -2.6281426E-06 | -6.7187873E-07 |
| 5 | -3.0480438E-04 | -1.7380119E-04 | -3.6610331E-05 | 6.2780840E-05 | 9.5788285E-07 | -1.6429810E-06 | -2.4802545E-06 |
| 6 | -5.8655217E-02 | -2.0917184E-02 | 1.6062322E-02 | 1.3200323E-01 | 1.4549135E-01 | 3.1627017E-02 | -6.9400047E-02 |
| 8 | 2.7508992E+00 | 2.6574860E+00 | -2.4187030E+00 | -4.4845308E+00 | -2.1773579E+00 | 1.4877129E+00 | 3.7827381E+00 |
| 9 | -5.1993522E-03 | -3.8667526E-03 | -6.5442043E-04 | 3.5812212E-04 | 5.5149146E-04 | 4.2539773E-04 | 2.0124978E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.3635669E-10 | 4.2519963E-11 | 2.4642917E-12 | -7.5372645E-12 |
| 4 | 5.9129031E-08 | 2.6842531E-07 | 2.6392422E-07 | 2.1576211E-07 |
| 5 | -1.9447676E-06 | -1.2247259E-06 | -2.7154630E-07 | 4.2258858E-07 |
| 6 | 1.6921584E-01 | -2.1987059E-01 | -9.6024239E-01 | 8.8070586E-01 |
| 8 | 8.2390345E+00 | 2.4455762E-01 | -1.9020265E+01 | 1.0361449E+01 |
| 9 | 3.7908012E-05 | -2.5975570E-05 | -4.5639461E-05 | 1.1767671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.76 | mm | 0.0701 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.33 | mm | 0.0186 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
