# Miniature camera lens, 4 elements, 5.415 mm

- lens: US10838172B2/example-2
- source: US10838172B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.415
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 4 elements and 8 aspheric surfaces. The focal length is
5.415 mm, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0625 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.239 | 0.612 | 1.547 / 56.1 | element 1, asphere |
| 2 | 7.613 | 0.03 | air | asphere |
| 3 | 163.03 | 0.236 | 1.658 / 21.5 | element 2, asphere |
| 4 | 3.488 | 1.585 | air | asphere |
| 5 | -5.127 | 1.265 | 1.547 / 56.1 | element 3, asphere |
| 6 | 4.907 | 0.125 | air | asphere |
| 7 | 28.221 | 0.71 | 1.642 / 23.9 | element 4, asphere |
| 8 | -49.849 | 0.03 | air | asphere |
| 9 | infinity | 0.11 | 1.517 / 64.2 |  |
| 10 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.95E-03 | 1.26E-02 | 8.66E-03 | -1.83E-02 | 3.59E-02 | 0 | 0 |
| 2 | 22.8 | 7.41E-02 | 3.03E-02 | 1.49E-02 | -1.19E-01 | 0 | 0 | 0 |
| 3 | 0 | 1.67E-01 | 2.37E-02 | -1.36E-01 | 4.13E-02 | -9.36E-03 | 1.12E-02 | 0 |
| 4 | 9.92 | 1.73E-01 | 9.17E-02 | -2.1E-01 | 9.17E-02 | 7.04E-01 | 0 | 0 |
| 5 | 14.8 | -6.65E-02 | -2.95E-02 | 1.32E-02 | -1.3E-03 | -7.47E-04 | -4.88E-03 | 0 |
| 6 | 3.45 | -5.39E-02 | 4.72E-03 | -1.25E-03 | -6.6E-05 | 7.36E-05 | -1.21E-05 | 0 |
| 7 | -6960 | -7.38E-02 | 6.25E-02 | -2.85E-02 | 7.53E-03 | -1.15E-03 | 9.53E-05 | -3.34E-06 |
| 8 | -4.61E+28 | -1.32E-01 | 7.95E-02 | -2.4E-02 | 3.9E-03 | -3.25E-04 | 1.07E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.415 | mm | 0.0217 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 7 and 8 were missing or had been read wrongly.
- Unclear: the patent prints the same A12 and A14 for surface 3 as in example 1, which looks like a
  copying fault. They are kept as printed. Light from the edge of the field is not focused by this
  table.
