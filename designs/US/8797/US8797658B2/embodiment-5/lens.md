# Miniature camera lens, 3 elements, 2.93 mm, f/2.7

- lens: US8797658B2/embodiment-5
- source: US8797658B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.7
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.93 mm at f/2.7, with a half field of 30.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.092 | 0.433 | 1.566 / 61.1 | element 1, asphere |
| 3 | 14.454 | 0.34 | air | asphere |
| 4 | -1.172 | 0.591 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.57 | 0.483 | air | asphere |
| 6 | 1.083 | 0.489 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.999 | 0.5 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3579 | 1.225E-01 | -1.9158E-01 | -4.7555E-01 | 4.481E+00 | -1.4445E+01 | 0 |
| 3 | -4.8415 | -1.9973E-01 | -1.2521E-01 | -1.7803E+00 | -2.0968E-01 | -5.355E-01 | 0 |
| 4 | -0.83277 | -3.8912E-01 | 4.0893E-01 | 1.6316E+00 | -1.6319E+01 | 4.0529E+00 | 4.5102E+01 |
| 5 | 4.0593 | -2.5022E-01 | 9.465E-01 | -3.5211E-01 | -1.2611E+00 | 2.3783E+00 | -9.784E-01 |
| 6 | -4.738 | -3.5614E-01 | 2.8194E-01 | -9.3091E-02 | -1.2499E-02 | 9.8036E-03 | -2.6804E-04 |
| 7 | -4.2132 | -2.7876E-01 | 1.9792E-01 | -8.9753E-02 | 1.7685E-02 | -4.718E-04 | -4.5338E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
