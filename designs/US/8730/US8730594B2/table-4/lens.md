# Miniature camera lens, 4 elements, 3.254 mm, f/2.39

- lens: US8730594B2/table-4
- source: US8730594B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.254
- f_number: 2.39
- half_field_deg: 34.7062
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.254 mm at
f/2.39.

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
- Half field: 34.7062 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.390283 | 0.6 | 1.534383 / 56.2012 | element 1, stop, asphere |
| 2 | -3.36177 | 0.05 | air | asphere |
| 3 | -3.40699 | 0.3 | 1.61422 / 25.5765 | element 2, asphere |
| 4 | 4.860116 | 0.571 | air | asphere |
| 5 | -2.0427 | 0.604 | 1.544135 / 55.9763 | element 3, asphere |
| 6 | -0.74176 | 0.097 | air | asphere |
| 7 | -66.6666 | 0.4 | 1.534383 / 56.2012 | element 4, asphere |
| 8 | 0.930527 | 0.3 | air | asphere |
| 9 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 10 | infinity | 0.692804 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.193E-02 | -1.957E-02 | -1.86564E-01 | 7.36126E-01 | -1.94079E+00 | 1.800171E+00 | 0 |
| 2 | 0 | 2.33877E-01 | -8.2902E-01 | 1.33872E-01 | 6.16611E-01 | 8.8397E-02 | -7.5814E-01 | 0 |
| 3 | 0 | 4.0175E-01 | -9.9147E-01 | 6.4008E-02 | 3.737553E+00 | -8.71176E+00 | 8.06443E+00 | 0 |
| 4 | 0 | 2.31036E-01 | -1.1402E-01 | -1.25906E+00 | 5.073E+00 | -7.88182E+00 | 4.95788E+00 | 0 |
| 5 | 0 | -3.14E-03 | -6.925E-02 | -2.2973E-01 | 5.00472E-01 | 5.45578E-01 | -2.42023E+00 | 0 |
| 6 | -0.60024 | 6.99389E-01 | -1.18383E+00 | 1.719871E+00 | -1.26434E+00 | 4.41837E-01 | 0 | 0 |
| 7 | 0 | -1.5423E-01 | -7.843E-02 | 2.50205E-01 | -2.117E-01 | 8.0131E-02 | -1.123E-02 | 0 |
| 8 | -7.42076 | -2.1551E-01 | 2.16347E-01 | -2.0344E-01 | 1.30067E-01 | -5.224E-02 | 1.02E-02 | -5.13E-04 |
| 10 | 0.133872 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.254 | mm | 0.013 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, conic
  constants.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- Field: the text prints this angle.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 30.7 degrees are totally reflected at surface 8. No single misprint
  was found that explains it, so the table stays as printed.
