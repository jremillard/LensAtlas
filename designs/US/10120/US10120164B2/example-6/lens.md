# Miniature camera lens, 5 elements, 5.04 mm, f/2.55

- lens: US10120164B2/example-6
- source: US10120164B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 2.55
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.04 mm at f/2.55, with a half field
of 25.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0436 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2222 | 0.716 | 1.54 / 56.1 | element 1, asphere |
| 2 | -7.5741 | 0.0872 | air | asphere |
| 3 | -3.7426 | 0.2436 | 1.64 / 23.5 | element 2, asphere |
| 4 | 3.163 | 0.3008 | air | asphere |
| 5 | -13.4542 | 0.363 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.2828 | 0.03 | air | asphere |
| 7 | -3.625 | 0.2364 | 1.54 / 56.1 | element 4, asphere |
| 8 | 392.9519 | 1.3221 | air | asphere |
| 9 | -6.7976 | 0.3469 | 1.54 / 56.1 | element 5, asphere |
| 10 | 6.9564 | 0.5614 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.2128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2492 | 1.0204E-02 | -1.8084E-03 | -2.5169E-03 | -1.1229E-02 | -5.4588E-03 | -1.8856E-02 | -1.0701E-02 |
| 2 | 0.0465 | -1.9186E-02 | 9.5127E-02 | -1.2991E-01 | 4.1485E-02 | -1.1564E-02 | 2.8741E-02 | -2.6093E-02 |
| 3 | -37.5099 | 7.1485E-02 | 1.9485E-01 | -2.2473E-01 | 1.0552E-01 | 1.5941E-01 | -6.4055E-02 | -1.8828E-02 |
| 4 | 4.6068 | 2.2907E-01 | -1.6428E-02 | 1.3331E+00 | -3.2953E+00 | 4.8237E+00 | -9.1326E-02 | 2.0156E+00 |
| 5 | -194.4062 | -2.2992E-01 | 5.1879E-02 | -2.8252E-01 | 6.6241E-01 | 1.1281E+00 | -2.0786E+00 | -1.0094E+00 |
| 6 | 15.3321 | -8.7497E-02 | -4.4003E-01 | 1.615E+00 | -2.171E+00 | 1.3887E+00 | -4.8614E-01 | -3.2812E-01 |
| 7 | -29.7108 | 2.326E-01 | -7.2424E-01 | 1.4967E+00 | -1.6083E+00 | 3.4629E-01 | 3.9133E-01 | -5.9058E-01 |
| 8 | -16.3712 | 3.0331E-01 | -6.5892E-02 | -8.0389E-01 | 2.1192E+00 | -2.7328E+00 | 1.8197E+00 | -5.1293E-01 |
| 9 | 1.2761 | -2.0304E-01 | 1.9286E-01 | -1.2592E-01 | 4.7775E-02 | -9.1247E-03 | 6.0838E-04 | 2.3787E-05 |
| 10 | -250.8044 | -1.5138E-01 | 1.0213E-01 | -5.2332E-02 | 1.4883E-02 | -2.3051E-03 | 1.507E-04 | -5.4138E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.18 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 1.98 | mm | 0.0158 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.62 | mm | 0.021 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.64 | mm | 0.0531 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -6.58 | mm | 0.0526 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -6.24 | mm | 0.0499 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  2.00611), `f_element2` (calculated -2.64213), `f_element4` (calculated -6.65021), `f_element5`
  (calculated -6.31093). The patent means something else, or the number was misread.
- Focal length: the table gives 5.183 mm and the patent prints 5.04. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent.
