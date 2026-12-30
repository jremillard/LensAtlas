# Miniature camera lens, 6 elements, 3.256 mm, f/2.04

- lens: US11307388B2/embodiment-2
- source: US11307388B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.256
- f_number: 2.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of ++−+−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.256 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.521 | 0.301 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 2.858 | 0.028 | air | asphere |
| 3 | 2.031 | 0.46 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 12.912 | 0.172 | air | asphere |
| 5 | 9.166 | 0.222 | 1.6447 / 22.48 | element 3, asphere |
| 6 | 5.575 | 0.247 | air | asphere |
| 7 | -4.302 | 0.386 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -1.956 | 0.175 | air | asphere |
| 9 | -0.773 | 0.317 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.14 | 0.03 | air | asphere |
| 11 | 1.121 | 0.896 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.131 | 1.045 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.386 | -1.5291E-01 | -5.9209E-02 | -1.1532E-01 | 2.5841E-01 | -1.3421E+00 | 2.6392E+00 | -1.9909E+00 |
| 2 | -33.116 | -2.5358E-01 | 2.3017E-01 | -2.925E-01 | 1.8468E-01 | 7.135E-01 | -1.6726E+00 | 9.9315E-01 |
| 3 | -15.663 | -7.5189E-02 | 1.1788E-01 | -3.8691E-03 | -2.4517E-02 | -4.1331E-02 | -6.2111E-02 | -1.3729E-02 |
| 4 | -20.919 | -6.6577E-02 | -7.8853E-02 | -9.7135E-02 | 1.5125E-01 | -8.4819E-02 | -4.072E-02 | 2.7974E-02 |
| 5 | 83.962 | -1.7711E-01 | -1.3297E-01 | -7.6662E-02 | 1.4383E-01 | 1.7092E-01 | -6.1878E-03 | -1.1521E-01 |
| 6 | 0.60064 | -5.3242E-02 | -9.693E-02 | 1.78E-03 | 8.0324E-02 | 2.7796E-02 | -5.4279E-02 | 3.05E-02 |
| 7 | -10.427 | -9.6733E-02 | 2.9127E-02 | 6.302E-03 | -4.2052E-02 | -2.7296E-02 | 7.28E-02 | -1.8975E-02 |
| 8 | 1.3669 | -1.0068E-01 | 6.9028E-02 | 2.5496E-02 | 5.0923E-03 | 8.2047E-03 | 3.7473E-03 | -2.783E+00 |
| 9 | -4.9384 | 1.405E-02 | -1.181E-02 | 1.2444E-02 | -2.0473E-03 | -7.736E-03 | -2.0136E-03 | 1.2047E-03 |
| 10 | -4.384 | 4.8202E-02 | -1.3911E-02 | -2.1106E-03 | 1.9867E-04 | 1.4041E-04 | 6.8451E-05 | 1.8193E-05 |
| 11 | -6.1659 | -7.0919E-02 | 1.0456E-02 | 1.3884E-04 | -4.3867E-05 | -4.7461E-06 | -2.126E-06 | 3.2805E-07 |
| 12 | -4.3126 | -3.9162E-02 | 7.0964E-03 | -9.6482E-04 | 5.4976E-05 | -2.9359E-07 | -1.2161E-07 | 5.7099E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.256 | mm | 0.013 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
