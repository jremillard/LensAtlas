# Miniature camera lens, 5 elements, 5.06 mm

- lens: US11493734B2/table-17
- source: US11493734B2
- example: Table 17, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly
including five lenses of +−++− or +−−+− refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 5.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2557 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3563 | 0.6861 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.7618 | 0.2661 | air | asphere |
| 3 | 27.0134 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2622 | 0.4574 | air | asphere |
| 5 | 5.7111 | 0.2534 | 1.55 / 56.1 | element 3, asphere |
| 6 | 6.2236 | 0.7311 | air | asphere |
| 7 | 13.6614 | 0.6486 | 1.67 / 20.4 | element 4, asphere |
| 8 | -9.7996 | 0.3526 | air | asphere |
| 9 | -2.6423 | 0.32 | 1.54 / 55.9 | element 5, asphere |
| 10 | 11.4358 | 0.8848 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3359 | -1.2415E-02 | -3.1692E-02 | 4.3873E-02 | 1.4817E-01 | -1.0312E+00 | 2.4188E+00 | -2.9301E+00 |
| 2 | -21.5824 | -8.1198E-03 | 1.4842E-01 | -1.1026E+00 | 5.5359E+00 | -1.6964E+01 | 3.1656E+01 | -3.4511E+01 |
| 3 | -95 | -3.4846E-02 | -2.4848E-01 | 4.2506E+00 | -2.7584E+01 | 1.0951E+02 | -2.7669E+02 | 4.328E+02 |
| 4 | 0.4731 | -3.5095E-02 | 9.361E-01 | -9.4885E+00 | 7.3118E+01 | -3.5323E+02 | 1.0719E+03 | -1.9858E+03 |
| 5 | -2.7406 | -1.3888E-01 | -5.6616E-02 | 7.5016E-01 | -2.0671E+00 | 3.4463E+00 | -3.6163E+00 | 2.3242E+00 |
| 6 | -3.9776 | -1.3042E-01 | -6.1618E-04 | 2.6767E-01 | -4.8902E-01 | 5.5099E-01 | -3.9592E-01 | 1.7135E-01 |
| 7 | 16.0983 | 2.8995E-02 | -2.7386E-01 | 3.5809E-01 | -2.6198E-01 | 4.8403E-02 | 6.4426E-02 | -4.8694E-02 |
| 8 | 9.5179 | 2.326E-01 | -6.3377E-01 | 8.1264E-01 | -7.0778E-01 | 4.2123E-01 | -1.6841E-01 | 4.3212E-02 |
| 9 | -0.2097 | 2.4695E-01 | -8.0229E-01 | 9.2194E-01 | -5.6984E-01 | 2.1398E-01 | -5.0424E-02 | 7.3181E-03 |
| 10 | 9.1294 | -5.0277E-02 | -2.0302E-01 | 2.4773E-01 | -1.3274E-01 | 4.0808E-02 | -7.7047E-03 | 8.859E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.827E+00 | -4.6535E-01 |
| 2 | 1.9687E+01 | -4.3208E+00 |
| 3 | -3.8262E+02 | 1.4633E+02 |
| 4 | 2.0519E+03 | -9.0587E+02 |
| 5 | -8.3863E-01 | 1.3073E-01 |
| 6 | -4.1612E-02 | 4.5851E-03 |
| 7 | 1.3401E-02 | -1.3454E-03 |
| 8 | -6.4142E-03 | 4.1742E-04 |
| 9 | -6.0008E-04 | 2.1334E-05 |
| 10 | -5.6971E-05 | 1.5665E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.097 | printed | lens table of Table 17 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | lens table of Table 17 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.59 | mm | 0.0447 | printed | lens table of Table 17 in text.md |
| f_element3 | focal length of element 3 in air |  | 108.15 | mm | 0.865 | printed | lens table of Table 17 in text.md |
| f_element4 | focal length of element 4 in air |  | 8.67 | mm | 0.0694 | printed | lens table of Table 17 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.97 | mm | 0.0318 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  107.276). The patent means something else, or the number was misread.
- Focal length: the table gives 4.99 mm and the patent prints 5.06. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
