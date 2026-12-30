# Miniature camera lens, 5 elements, 4.428 mm

- lens: US9279957B2/example-10
- source: US9279957B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.428
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.428
mm.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.278 | air | stop |
| 2 | 1.17174 | 0.557 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 101.21828 | 0.101 | air | asphere |
| 4 | -8.52605 | 0.334 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.10246 | 0.243 | air | asphere |
| 6 | 253.1253 | 0.354 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 7.08468 | 0.35 | air | asphere |
| 8 | -4.62732 | 0.427 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -2.28837 | 0.246 | air | asphere |
| 10 | 2.81503 | 0.351 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 1.4594 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.726 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.963101393 | 4.1325089E-02 | 7.7959667E-02 | -3.1320039E-01 | 7.3615786E-01 | -1.2805754E+00 | 1.0422927E+00 | -4.0402215E-01 |
| 3 | -24.337736 | -7.0438383E-02 | 1.2689897E-01 | -1.6510709E-02 | -3.3618937E-01 | -3.171041E-01 | 1.2488311E+00 | -7.8867528E-01 |
| 4 | 0.451218 | 1.0524624E-01 | 2.795974E-01 | -1.2882128E-01 | -6.9518976E-01 | 8.855114E-01 | 3.3513814E-01 | -5.9764108E-01 |
| 5 | 2.1182039 | 2.0460167E-01 | 9.378871E-01 | -3.108352E+00 | 1.1989263E+01 | -2.7274104E+01 | 4.1138655E+01 | -2.6221811E+01 |
| 6 | -0.299991 | -1.7148265E-01 | 2.9051562E-01 | -5.2650666E-02 | 1.2799215E+00 | -6.0805643E-01 | -6.5701417E+00 | 1.0955959E+01 |
| 7 | -0.64529186 | -1.9176138E-01 | 1.7502659E-01 | -3.4890662E-01 | 8.6734211E-01 | -1.2626762E+00 | 8.7271985E-01 | -1.2234385E-01 |
| 8 | -3.360297 | -7.2840681E-02 | -8.4242604E-01 | 2.9509268E+00 | -8.6810396E+00 | 1.3687948E+01 | -1.1500705E+01 | 3.7304276E+00 |
| 9 | -2.8311731 | -2.669946E-01 | 9.112604E-02 | -1.0539776E-01 | 1.2739701E-02 | -7.4356044E-02 | 6.4549028E-02 | -1.2957543E-02 |
| 10 | -0.89955412 | -7.9144306E-01 | 7.1344844E-01 | -2.9852745E-01 | 5.3475537E-02 | 1.5902396E-03 | -1.9540075E-03 | 1.712232E-04 |
| 11 | -11.909351 | -3.3970419E-01 | 2.9895759E-01 | -1.5487925E-01 | 5.0278107E-02 | -9.7894164E-03 | 1.0056192E-03 | -4.1181094E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.428 | mm | 0.0177 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** real rays do not meet with the printed terms; without A14 of surface 4
  (printed 3.3513814E-01) they do, so that number is probably a misprint. The printed number is
  kept.
