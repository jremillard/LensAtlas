# Miniature camera lens, 4 elements, 3.04 mm

- lens: US11960059B2/example-1
- source: US11960059B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.40.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1606 | air | 0 in the patent, stop |
| 2 | 1.4418 | 0.7301 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -2709.3893 | 0.1544 | air | 2 in the patent, asphere |
| 4 | -8.7409 | 0.3145 | 1.65 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | 6.5108 | 0.3832 | air | 4 in the patent, asphere |
| 6 | -4.225 | 0.7586 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.708 | 0.1518 | air | 6 in the patent, asphere |
| 8 | 146.2394 | 0.3 | 1.56 / 38.8 | 7 in the patent, element 4, asphere |
| 9 | 0.7341 | 0.4146 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4229 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -18.8168 | 0.72866 | -2.41 | 6.8803 | -13.556 | 15.099 | -7.3163 |  |  |  |
| 3 | -50.4026 | -0.20344 | -0.18575 | 0.22806 | -0.3921 | 0.84204 | -0.73847 |  |  |  |
| 4 | -2.0565 | -0.25403 | -0.17681 | 0.43399 | 0.51446 | -1.0714 | 0.4556 |  |  |  |
| 5 | -9.3033 | -0.035039 | 0.01951 | -0.051609 | 0.96597 | -1.4592 | 0.77828 |  |  |  |
| 6 | 4.6909 | 0.0047412 | -0.089438 | -0.1132 | -1.1347 | 5.1729 | -9.3406 | 8.1728 | -2.8308 |  |
| 7 | -4.5359 | -0.26715 | 0.71094 | -2.1289 | 3.7707 | -4.0481 | 2.5376 | -0.80632 | 0.092285 |  |
| 8 | 5.9985 | -0.10627 | -0.24778 | 0.39789 | -0.26203 | 0.10656 | -0.029992 | 0.0056033 | -0.00056212 | 1.6782e-05 |
| 9 | -5.817 | -0.17681 | 0.10511 | -0.04561 | 0.0099957 | 0.0016614 | -0.0021138 | 0.00072542 | -0.0001205 | 8.1804e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.088 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.45 | mm | 0.0116 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -1.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A12 of its surface 6 as 4.0481; -4.0481 is used here. The terms before and after
  it change their sign from one to the next, and only then real rays come to a focus off the axis.
- The focal length of the single lens `f_element3` differs from the table by 0.9 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
- Focal length: the table gives 2.964 mm and the patent prints 3.04. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
