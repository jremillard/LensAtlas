# Camera lens, 7 elements, 6.15697 mm, f/1.87

- lens: US11988896B2/example-3
- source: US11988896B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.15697
- f_number: 1.87
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.15697 mm at f/1.87, with a half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3083 | 0.926279 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 9.37212 | 0.104074 | air | asphere |
| 3 | 6.871 | 0.27 | 1.6776 / 19.25 | element 2, asphere |
| 4 | 3.86852 | 0.363672 | air | asphere |
| 5 | 37.6246 | 0.345239 | 1.6187 / 25.95 | element 3, asphere |
| 6 | -99.401 | 0.280264 | air | asphere |
| 7 | 37.8645 | 0.28 | 1.6776 / 19.25 | element 4, asphere |
| 8 | 15.8814 | 0.730272 | air | asphere |
| 9 | 10.8498 | 0.418965 | 1.5704 / 37.36 | element 5, asphere |
| 10 | 6.30204 | 0.390733 | air | asphere |
| 11 | 2.75753 | 0.826713 | 1.5459 / 56.11 | element 6, asphere |
| 12 | 18.53 | 0.760994 | air | asphere |
| 13 | -14.6467 | 0.49 | 1.5459 / 56.11 | element 7, asphere |
| 14 | 3.14982 | 0.339027 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.463769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.938 | -1.5E-02 | 1.57E-01 | -5.68E-01 | 1.317E+00 | -2.062E+00 | 2.263E+00 | -1.781E+00 |
| 2 | 21.744 | -2.9E-02 | 6.1E-02 | -1.92E-01 | 5.09E-01 | -9.47E-01 | 1.236E+00 | -1.155E+00 |
| 3 | 16.968 | -7.2E-02 | 3.57E-01 | -1.859E+00 | 6.711E+00 | -1.6452E+01 | 2.8249E+01 | -3.4785E+01 |
| 4 | 3.3 | 8E-03 | -4.19E-01 | 3.365E+00 | -1.5787E+01 | 4.904E+01 | -1.05827E+02 | 1.62932E+02 |
| 5 | -88.88 | 4E-02 | -6.8E-01 | 4.79E+00 | -2.0985E+01 | 6.1511E+01 | -1.25867E+02 | 1.8437E+02 |
| 6 | 95 | -3.4E-02 | 1.55E-01 | -1.002E+00 | 4.132E+00 | -1.1323E+01 | 2.1469E+01 | -2.8957E+01 |
| 7 | -95 | -1.3E-02 | -5.07E-01 | 2.983E+00 | -1.0801E+01 | 2.6089E+01 | -4.3941E+01 | 5.2909E+01 |
| 8 | 61.516 | -6.4E-02 | 8.3E-02 | -3.02E-01 | 7.78E-01 | -1.391E+00 | 1.759E+00 | -1.601E+00 |
| 9 | 11.931 | -5.5E-02 | 1.3E-02 | 4.1E-02 | -8E-02 | 8.1E-02 | -5.5E-02 | 2.7E-02 |
| 10 | -82.269 | -7E-02 | 1.9E-02 | 3E-03 | 0 | -8E-03 | 9E-03 | -5E-03 |
| 11 | -6.838 | 3E-03 | -1.6E-02 | 1.2E-02 | -6E-03 | 2E-03 | -1E-03 | 0 |
| 12 | -2.326 | 4.1E-02 | -2.9E-02 | 1.1E-02 | -2E-03 | 0 | 0 | 0 |
| 13 | -4.191 | -4.6E-02 | -4E-03 | 9E-03 | -3E-03 | 1E-03 | 0 | 0 |
| 14 | -15.83 | -1E-02 | -1.8E-02 | 1.2E-02 | -4E-03 | 1E-03 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.017E+00 | -4.21E-01 |
| 2 | 7.83E-01 | -3.87E-01 |
| 3 | 3.1099E+01 | -2.0216E+01 |
| 4 | -1.81383E+02 | 1.46308E+02 |
| 5 | -1.95763E+02 | 1.50894E+02 |
| 6 | 2.8193E+01 | -1.9879E+01 |
| 7 | -4.6094E+01 | 2.9079E+01 |
| 8 | 1.06E+00 | -5.1E-01 |
| 9 | -1E-02 | 3E-03 |
| 10 | 2E-03 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.15697 | mm | 0.006 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.644 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms too coarse:** the patent prints them with three decimals only, up to A20. They
  describe the surfaces near the axis, up to about 0.6 mm. Farther out the rounding errors are
  larger than the aspheric shape, so the lens cannot be calculated at its printed F-number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
