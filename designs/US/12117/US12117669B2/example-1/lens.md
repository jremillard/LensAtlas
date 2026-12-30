# Wide-angle lens, 4 elements, 1.6 mm

- lens: US12117669B2/example-1
- source: US12117669B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: not given
- half_field_deg: 57.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.6 mm, with a half
field of 57.7 degrees.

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
- Half field: 57.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0113 | air | 0 in the patent, stop |
| 2 | 12.0218 | 0.34 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -2.3768 | 0.1274 | air | 2 in the patent, asphere |
| 4 | 2.2578 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.8146 | 0.1433 | air | 4 in the patent, asphere |
| 6 | -2.5383 | 0.7723 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.5967 | 0.03 | air | 6 in the patent, asphere |
| 8 | 0.9783 | 0.33 | 1.64 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 0.4885 | 0.4505 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2796 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.6802 | -9.6468E-03 | -3.9733E-04 | -6.7023E-06 | 2.5686E-06 | 1.4748E-07 | 1.1937E-06 | -1.8927E-06 |
| 3 | -0.2302 | -6.7844E-02 | 3.9678E-03 | -4.009E-05 | 3.4002E-05 | 0 | 0 | 0 |
| 4 | -90 | -1.2596E-01 | 9.2042E-03 | 1.6879E-03 | -1.1578E-03 | -9.9911E-05 | -2.2714E-05 | -5.0478E-05 |
| 5 | -5.6492 | -1.5763E-01 | 5.9155E-03 | -3.762E-03 | -1.7863E-03 | -4.6201E-04 | -3.8001E-04 | -7.9468E-05 |
| 6 | 5.4273 | 1.6765E-01 | 9.3403E-03 | 4.0136E-03 | -3.1805E-04 | -7.4632E-04 | -2.7469E-04 | 1.4804E-04 |
| 7 | -0.9672 | 1.468E-01 | 1.9285E-02 | 2.2374E-02 | 3.3265E-03 | 1.431E-03 | -5.3777E-04 | -4.5581E-04 |
| 8 | -1.1437 | -9.6995E-01 | 1.3341E-01 | -1.4441E-02 | 5.5383E-03 | -1.6218E-03 | -2.1634E-03 | 5.005E-05 |
| 9 | -2.9706 | -8.2284E-01 | 1.016E-01 | -2.9286E-02 | 7.1527E-03 | -6.1766E-03 | -3.1779E-03 | -1.5304E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.9258E-06 | -1.9175E-06 |
| 3 | 0 | 0 |
| 4 | -2.5938E-05 | -5.9761E-06 |
| 5 | -2.3448E-05 | 8.1695E-06 |
| 6 | -2.8639E-06 | -4.3517E-05 |
| 7 | -2.9797E-04 | -5.8711E-05 |
| 8 | -2.9696E-05 | -2.8773E-05 |
| 9 | -5.3999E-04 | 4.8761E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.032 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 1.577 mm and the patent prints 1.6. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
