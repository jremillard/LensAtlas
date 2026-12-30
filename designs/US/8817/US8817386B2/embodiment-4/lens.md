# Miniature camera lens, 4 elements, 3.84 mm, f/2.88

- lens: US8817386B2/embodiment-4
- source: US8817386B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2.88
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.84 mm at f/2.88, with a half field
of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23895 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.6886 | -0.021 | air | asphere |
| 3 | infinity | 0.078 | air | stop |
| 4 | -3.8725 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.579 | 0.536 | air | asphere |
| 6 | -1.05447 | 0.509 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.95029 | 0.782 | air | asphere |
| 8 | -50 | 0.374 | 1.535 / 56.3 | element 4, asphere |
| 9 | 2.5774 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.22185 | 3.04078E-01 | -2.5328E-01 | -1.31092E-01 | 4.93693E-01 | -9.09364E-01 | 3.93711E-02 |
| 2 | -10 | -1.13692E-02 | 1.07236E-01 | -9.91939E-01 | 2.24439E+00 | -3.84468E+00 | 2.83324E+00 |
| 4 | 0 | 3.02758E-01 | -4.89684E-02 | 1.64227E-01 | -1.91037E+00 | 5.33977E+00 | -4.3573E+00 |
| 5 | 1 | 3.65117E-01 | -9.57408E-02 | 6.2212E-01 | -1.06102E+00 | 1.87668E+00 | -8.58452E-01 |
| 6 | -0.440695 | -1.38098E-01 | -1.13477E-01 | 6.38811E-01 | -1.13162E+00 | 2.66762E+00 | -1.84926E+00 |
| 7 | -0.83051 | -4.29841E-02 | 8.18889E-02 | -3.62666E-01 | 6.89142E-01 | -2.3503E-01 | -6.14585E-02 |
| 8 | 1 | -1.30233E-01 | 3.7339E-02 | 8.73228E-03 | -6.17654E-03 | 1.14837E-03 | -7.50108E-05 |
| 9 | -0.979463 | -1.83464E-01 | 7.78717E-02 | -2.78686E-02 | 6.66107E-03 | -8.69224E-04 | 4.60516E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
