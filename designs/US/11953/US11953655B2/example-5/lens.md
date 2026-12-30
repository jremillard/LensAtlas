# Miniature camera lens, 7 elements, 4.11 mm

- lens: US11953655B2/example-5
- source: US11953655B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: not given
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.11 mm, with a half field of 40.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5732 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.365 | 0.7536 | 1.81 / 46.6 | element 1, asphere |
| 2 | 7.6265 | 0.04 | air | asphere |
| 3 | 3.7208 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.8138 | 0.1732 | air | asphere |
| 5 | 3.7497 | 0.4571 | 1.55 / 56.1 | element 3, asphere |
| 6 | 14.4691 | 0.4038 | air | asphere |
| 7 | -25.7531 | 0.4328 | 1.55 / 56.1 | element 4, asphere |
| 8 | -200 | 0.1342 | air | asphere |
| 9 | 2.9783 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 2.7437 | 0.2471 | air | asphere |
| 11 | 7.0065 | 0.5776 | 1.55 / 56.1 | element 6, asphere |
| 12 | -2.0377 | 0.3598 | air | asphere |
| 13 | -4.2784 | 0.3 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.2952 | 0.3653 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0771 | -4.4051E-03 | 1.306E-02 | -3.5834E-02 | 5.5479E-02 | -5.2407E-02 | 3.0425E-02 | -1.0626E-02 |
| 2 | -4.7185 | -3.7631E-02 | 1.9187E-01 | -3.5951E-01 | 4.0187E-01 | -2.9598E-01 | 1.436E-01 | -4.3918E-02 |
| 3 | 0.4873 | -1.3081E-01 | 4.0775E-01 | -7.3498E-01 | 8.217E-01 | -6.1445E-01 | 3.0254E-01 | -9.2817E-02 |
| 4 | 0.0731 | -1.1212E-01 | 2.1894E-01 | -3.2557E-01 | 2.8872E-01 | -1.442E-01 | 1.9283E-02 | 1.749E-02 |
| 5 | 0.9768 | -2.2708E-02 | 6.5389E-02 | -7.9116E-02 | 1.0127E-01 | -7.9702E-02 | 4.484E-02 | -1.753E-02 |
| 6 | 25 | -8.6125E-03 | -3.8994E-02 | 1.8973E-01 | -4.6256E-01 | 7.2732E-01 | -7.0576E-01 | 4.1641E-01 |
| 7 | -99 | -3.1123E-02 | -6.3067E-02 | 1.1406E-01 | -3.1098E-01 | 5.6002E-01 | -6.3518E-01 | 4.3332E-01 |
| 8 | -99 | -8.6937E-02 | -5.4755E-02 | 2.8689E-01 | -6.3243E-01 | 7.1937E-01 | -4.8525E-01 | 1.9996E-01 |
| 9 | -61.4367 | 5.1357E-02 | -5.4136E-01 | 1.26E+00 | -1.6555E+00 | 1.3106E+00 | -6.4781E-01 | 1.9928E-01 |
| 10 | -36.3998 | 3.6336E-02 | -4.2391E-01 | 7.9717E-01 | -8.2133E-01 | 5.0253E-01 | -1.86E-01 | 4.0796E-02 |
| 11 | -50.0641 | 6.774E-02 | -1.5091E-01 | 6.247E-02 | 5.8962E-02 | -9.1398E-02 | 5.2572E-02 | -1.6061E-02 |
| 12 | -6.0634 | 8.0834E-02 | -7.0306E-02 | -3.7547E-02 | 8.6596E-02 | -5.5578E-02 | 1.8408E-02 | -3.4126E-03 |
| 13 | -17.3677 | -1.1311E-01 | -4.8498E-02 | 7.2443E-02 | -3.0273E-02 | 6.8412E-03 | -9.3816E-04 | 7.8589E-05 |
| 14 | -0.4462 | -2.1195E-01 | 1.0059E-01 | -3.7747E-02 | 1.015E-02 | -1.8827E-03 | 2.197E-04 | -1.4179E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.0494E-03 | -1.6802E-04 |
| 2 | 7.6198E-03 | -5.6619E-04 |
| 3 | 1.5861E-02 | -1.129E-03 |
| 4 | -9.8448E-03 | 1.7131E-03 |
| 5 | 3.8118E-03 | -2.2535E-04 |
| 6 | -1.3526E-01 | 1.8754E-02 |
| 7 | -1.6174E-01 | 2.5287E-02 |
| 8 | -4.7243E-02 | 4.9337E-03 |
| 9 | -3.5547E-02 | 2.8397E-03 |
| 10 | -4.8791E-03 | 2.4538E-04 |
| 11 | 2.5767E-03 | -1.7022E-04 |
| 12 | 3.368E-04 | -1.3816E-05 |
| 13 | -3.7252E-06 | 7.6945E-08 |
| 14 | 3.9031E-07 | -9.0509E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.99 | mm | 0.0319 | printed | lens table of Example 5 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.74 | mm | 0.0219 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.58 | mm | 0.0446 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 9.12 | mm | 0.073 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -54.14 | mm | 0.433 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -91.02 | mm | 0.728 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.96 | mm | 0.0237 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.08498). The
  patent means something else, or the number was misread.
