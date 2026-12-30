# Miniature camera lens, 6 elements, 5.8 mm

- lens: US11487049B2/example-2
- source: US11487049B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: not given
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 10 aspheric surfaces. The focal length is 5.8 mm, with a half field of
20.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.77 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1985 | 0.23 | 1.55 / 56.1 | element 1 |
| 2 | -4.9885 | 0.1384 | air |  |
| 3 | 1.4744 | 0.9781 | 1.55 / 56.1 | element 2, asphere |
| 4 | 1000 | 0.0792 | air | asphere |
| 5 | 15.787 | 0.2008 | 1.66 / 21.5 | element 3, asphere |
| 6 | 2.3545 | 0.7719 | air | asphere |
| 7 | -3.0483 | 0.2157 | 1.65 / 23.5 | element 4, asphere |
| 8 | -2.9385 | 0.0816 | air | asphere |
| 9 | -4.6321 | 0.2 | 1.55 / 56.1 | element 5, asphere |
| 10 | -73.903 | 0.944 | air | asphere |
| 11 | -5.0528 | 0.7755 | 1.65 / 23.5 | element 6, asphere |
| 12 | -6.8151 | 0.2894 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.6453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.2788 | 8.295E-03 | 4.148E-03 | -5.62E-03 | 1.6726E-02 | -1.977E-02 | 1.1831E-02 | -2.88E-03 | 0 | 0 |
| 4 | -99 | -3.01E-03 | 1.2975E-01 | -1.9918E-01 | 1.5679E-01 | -6.286E-02 | 4.931E-03 | 3.123E-03 | 0 | 0 |
| 5 | 88.1047 | -1.0107E-01 | 3.6352E-01 | -6.1741E-01 | 6.2974E-01 | -3.7504E-01 | 1.1554E-01 | -1.143E-02 | 0 | 0 |
| 6 | -11.4622 | 2.0446E-02 | 8.5194E-02 | -8.147E-02 | -2.4986E-01 | 6.6525E-01 | -6.0008E-01 | 1.944E-01 | 0 | 0 |
| 7 | -15.22 | -1.4854E-01 | -1.91E-02 | 7.9712E-01 | -5.6448E+00 | 1.8782E+01 | -4.0569E+01 | 5.5723E+01 | -4.3031E+01 | 1.3774E+01 |
| 8 | -90.5994 | -5.9725E-01 | 3.2551E+00 | -1.488E+01 | 5.4157E+01 | -1.4902E+02 | 2.7876E+02 | -3.2751E+02 | 2.1725E+02 | -6.2199E+01 |
| 9 | -32.4972 | -4.6046E-01 | 1.8106E+00 | -4.5956E+00 | 6.729E+00 | -7.3016E+00 | 6.1585E+00 | -2.8038E+00 | 0 | 0 |
| 10 | 99 | -2.5376E-01 | 7.8356E-01 | -1.5539E+00 | 1.9312E+00 | -1.3828E+00 | 5.0621E-01 | -7.054E-02 | 0 | 0 |
| 11 | -86.7239 | -2.0529E-01 | 2.9671E-01 | -3.5643E-01 | 3.2706E-01 | -2.0614E-01 | 8.5622E-02 | -2.231E-02 | 3.291E-03 | -2.1E-04 |
| 12 | 4.4489 | -9.736E-02 | 7.2309E-02 | -4.766E-02 | 2.2889E-02 | -7.45E-03 | 1.545E-03 | -1.9E-04 | 1.02E-05 | -8.9E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 43.87 | mm | 0.351 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.24 | mm | 0.0339 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 71.49 | mm | 0.572 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -9.06 | mm | 0.0725 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | -36.63 | mm | 0.293 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element4` (calculated
  70.7525). The patent means something else, or the number was misread.
- Space behind surface 2: the patent prints 0.7700 up to the stop and -0.6316 from there, together
  0.1384. The file had only the first number.
- **Doubtful values:** `f` (calculated 5.716). The spaces of the table add up to the printed length
  of 5.76.
