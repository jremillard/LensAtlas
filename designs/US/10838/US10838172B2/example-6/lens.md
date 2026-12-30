# Miniature camera lens, 6 elements, 5.52 mm, f/2.8

- lens: US10838172B2/example-6
- source: US10838172B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 6 elements and 12 aspheric surfaces. The focal length is
5.52 mm at f/2.8, with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2585 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.461 | 0.843 | 1.547 / 56.1 | element 1, asphere |
| 2 | 82.619 | 0.036 | air | asphere |
| 3 | 12.645 | 0.2 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.608 | 1.044 | air | asphere |
| 5 | 6.829 | 0.23 | 1.658 / 21.5 | element 3, asphere |
| 6 | 4.92 | 0.517 | air | asphere |
| 7 | -4.099 | 0.263 | 1.547 / 56.1 | element 4, asphere |
| 8 | -3.96 | 0.03 | air | asphere |
| 9 | -78.57 | 0.879 | 1.547 / 56.1 | element 5, asphere |
| 10 | 2.539 | 0.19 | air | asphere |
| 11 | 6.831 | 0.562 | 1.658 / 21.5 | element 6, asphere |
| 12 | -80.537 | 0.03 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0185 | 4.98E-03 | -3.64E-03 | 1.54E-02 | -1.35E-02 | 6.16E-03 | 0 | 0 |
| 2 | 0 | 6.17E-02 | -6.38E-02 | 1.01E-01 | -7.17E-02 | 1.96E-02 | 6.99E-04 | 0 |
| 3 | -24.5 | 3.66E-02 | -3.24E-02 | 1.07E-01 | -9.61E-02 | 3.67E-02 | -1.67E-04 | 0 |
| 4 | -0.579 | 3.07E-02 | -1.32E-02 | 4.72E-01 | -1.5E+00 | 2.85E+00 | -2.8E+00 | 1.19E+00 |
| 5 | 17.6 | -1.77E-01 | -6.43E-02 | 3.82E-01 | -6.51E-01 | 4.86E-01 | -7.07E-02 | -4.28E-02 |
| 6 | -10.9 | -1.88E-01 | 5.84E-04 | 2.02E-01 | -3.3E-01 | 2.44E-01 | -6.15E-02 | 0 |
| 7 | 10.7 | -8.54E-02 | -1.98E-02 | 4.22E-02 | -3.09E-02 | 1.06E-02 | -1.79E-03 | 0 |
| 8 | 5.22 | 1.98E-02 | -8.17E-04 | -8.53E-04 | -1.7E-04 | -1.56E-05 | -3.85E-06 | 0 |
| 9 | 0 | -2.3E-02 | -9.49E-04 | 6.98E-05 | 2.79E-05 | 8.39E-06 | 2.38E-06 | 0 |
| 10 | -16.4 | -2.84E-02 | 2.35E-03 | -1.41E-03 | 1.68E-04 | 1.3E-05 | -4.07E-06 | 0 |
| 11 | -219 | -8.16E-02 | 6.22E-02 | -2.85E-02 | 7.55E-03 | -1.15E-03 | 9.51E-05 | -3.39E-06 |
| 12 | -1.29E+26 | -1.31E-01 | 7.6E-02 | -2.35E-02 | 3.93E-03 | -3.25E-04 | 1.02E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surface 12 were missing or had been read wrongly.
