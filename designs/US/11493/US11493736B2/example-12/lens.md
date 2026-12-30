# Miniature camera lens, 7 elements, 3.94 mm

- lens: US11493736B2/example-12
- source: US11493736B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.94 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1777 | air | 0 in the patent, stop |
| 2 | 1.7153 | 0.3018 | 1.54 / 55.7 | 1 in the patent, element 1, asphere |
| 3 | 1.4632 | 0.0817 | air | 2 in the patent, asphere |
| 4 | 1.625 | 0.6215 | 1.55 / 64.1 | 3 in the patent, element 2, asphere |
| 5 | 21.4031 | 0.0469 | air | 4 in the patent, asphere |
| 6 | 3.5837 | 0.2864 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.4525 | 0.2911 | air | 6 in the patent, asphere |
| 8 | -8.6712 | 0.2791 | 1.54 / 55.7 | 7 in the patent, element 4, asphere |
| 9 | -8.7443 | 0.1869 | air | 8 in the patent, asphere |
| 10 | 4.3575 | 0.3166 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 6.5349 | 0.3042 | air | 10 in the patent, asphere |
| 12 | -12.4344 | 0.5272 | 1.55 / 64.1 | 11 in the patent, element 6, asphere |
| 13 | -19.6927 | 0.0913 | air | 12 in the patent, asphere |
| 14 | 1.9067 | 0.7154 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 1.2858 | 0.3218 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4043 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.9208 | 7.3377E-02 | -5.8549E-02 | 0 | 0 | 0 | 0 |
| 3 | -0.7227 | -4.3935E-02 | -2.5147E-02 | -1.939E-02 | -8.4062E-03 | 0 | 0 |
| 4 | -0.0934 | -8.6126E-03 | -5.102E-03 | 1.0029E-02 | 0 | 0 | 0 |
| 5 | 69.4031 | -1.4847E-01 | 1.1494E-01 | 0 | 0 | 0 | 0 |
| 6 | -2.4087 | -1.6306E-01 | 5.4747E-02 | 0 | 0 | 0 | 0 |
| 7 | -2.1997 | -1.4603E-02 | -2.3109E-03 | 6.1959E-03 | 0 | 0 | 0 |
| 8 | -12.7355 | -6.0764E-02 | 7.3013E-02 | 2.0139E-02 | -1.7693E-02 | 0 | 0 |
| 9 | 52.568 | -1.5916E-01 | 1.2257E-01 | -2.2667E-02 | 2.4671E-02 | 0 | 0 |
| 10 | -79.0815 | -1.0173E-02 | -1.5173E-01 | 1.1403E-01 | -2.8944E-02 | 0 | 0 |
| 11 | 11.9114 | 2.8493E-02 | -1.4921E-01 | 7.4445E-02 | -1.1873E-02 | 0 | 0 |
| 12 | -74.1603 | 2.3269E-01 | -2.6008E-01 | 1.6242E-01 | -7.9131E-02 | 2.1879E-02 | -2.3335E-03 |
| 13 | 66.3152 | 6.3943E-02 | -4.6966E-02 | 7.5873E-03 | -1.2654E-03 | 5.1295E-04 | -6.3556E-05 |
| 14 | -7.309 | -1.6925E-01 | 5.2584E-03 | 2.0916E-02 | -6.1345E-03 | 7.0199E-04 | -2.9657E-05 |
| 15 | -4.0109 | -9.3256E-02 | 2.2699E-02 | -3.0433E-03 | 1.1921E-04 | 1.2089E-05 | -9.3888E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.061 | printed | lens table of Example 12 in text.md |
| f_element1 | focal length of element 1 in air |  | -31.88 | mm | 0.255 | printed | lens table of Example 12 in text.md |
| f_element6 | focal length of element 6 in air |  | -63.42 | mm | 0.507 | printed | lens table of Example 12 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.19 | mm | 0.0255 | printed | lens table of Example 12 in text.md |
| f_element7 | focal length of element 7 in air |  | -12.31 | mm | 0.0985 | printed | lens table of Example 12 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.97 | mm | 0.104 | printed | lens table of Example 12 in text.md |
| f_element4 | focal length of element 4 in air |  | 5804.21 | mm | 46.4 | printed | lens table of Example 12 in text.md |
| f_element5 | focal length of element 5 in air |  | 18.54 | mm | 0.148 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  3.16204), `f_element4` (calculated 5669.58). The patent means something else, or the number was
  misread.
- Focal length: the table gives 3.899 mm and the patent prints 3.94. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
