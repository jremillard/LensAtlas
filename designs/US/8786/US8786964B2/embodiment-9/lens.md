# Miniature camera lens, 3 elements, 2.06 mm, f/2.85

- lens: US8786964B2/embodiment-9
- source: US8786964B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.85
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.06 mm at f/2.85, with a half field
of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 0.713 | 0.348 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.913 | 0.094 | air | asphere |
| 4 | -2.701 | 0.204 | 1.65 / 21.4 | element 2, asphere |
| 5 | infinity | 0.302 | air | asphere |
| 6 | -26.455 | 0.72 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.485 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3997 | -1.4933E-01 | 1.3064E+00 | -1.5624E+01 | 1.7483E+01 | -1.2213E+02 | 0 | 0 |
| 3 | -30 | -1.0022E+00 | -6.4357E+00 | 3.6118E+01 | -7.7136E+01 | -1.8695E+02 | 0 | 0 |
| 4 | -26.581 | -1.5624E+00 | 4.6415E+00 | -1.2439E+01 | 2.3549E+02 | -8.8752E+02 | 0 | 0 |
| 5 | -1 | -4.3331E-01 | 4.0499E+00 | 6.1344E+00 | 7.0603E+01 | -1.4776E+02 | 0 | 0 |
| 6 | -1 | -1.3087E+00 | -2.4324E+00 | 1.6875E+01 | -9.4124E+01 | 1.8086E+02 | -4.9764E+02 | 6.135E+02 |
| 7 | -0.39061 | -4.4343E-01 | 1.1347E-01 | -1.1546E-01 | 1.0894E-02 | -3.5398E-02 | -1.6754E-02 | 1.9255E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
