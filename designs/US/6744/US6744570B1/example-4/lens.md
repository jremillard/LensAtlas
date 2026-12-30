# Miniature camera lens, 4 elements, 5.457 mm, f/3.2

- lens: US6744570B1/example-4
- source: US6744570B1
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.457
- f_number: 3.2
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 4 elements
and 7 aspheric surfaces. The focal length is 5.457 mm at f/3.2, with a half field of 14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.253 | 1.288 | 1.48749 / 70.44 | element 1, asphere |
| 2 | -86.056 | 0.579 | air | asphere |
| 3 | infinity | 1.036 | air | stop |
| 4 | -2.672 | 1.199 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.179 | 0.1 | air | asphere |
| 6 | -4.423 | 1.022 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -7.099 | 0.2 | air |  |
| 8 | -6.526 | 0.956 | 1.53048 / 55.72 | element 4, asphere |
| 9 | 2.573 | 0.5 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.398552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.38046 | 6.0178E-03 | -1.2105E-03 | 8.6233E-04 | -1.5712E-04 |
| 2 | -15 | 1.5001E-02 | -5.3033E-03 | 1.2331E-03 | -2.9962E-04 |
| 4 | 0.1867 | -3.7808E-02 | -7.6004E-02 | 7.9954E-02 | -1.4867E-02 |
| 5 | -0.74145 | 5.1279E-04 | -2.3878E-03 | -2.1119E-03 | 3.1651E-03 |
| 6 | -0.30076 | -3.7699E-02 | 1.6425E-02 | -5.3665E-04 | -7.7077E-04 |
| 8 | 0 | 2.2716E-04 | 1.0393E-03 | 3.4646E-06 | -4.2799E-06 |
| 9 | -6.6964 | -2.681E-02 | 3.2076E-03 | -3.7062E-04 | 1.7192E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.457 | mm | 0.0218 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
