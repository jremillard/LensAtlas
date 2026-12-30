# Optical disc lens or collimator, 6 elements, 3.708 mm, f/2.2

- lens: US9285568B2/example-1
- source: US9285568B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.708
- f_number: 2.2
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by SONY CORPORATION from the patent "Image pickup lens and image
pickup unit". It has 6 elements and 10 aspheric surfaces. The focal length is 3.708 mm at f/2.2,
with a half field of 38.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.531 | 0.334 | 1.5346 / 56.27 | element 1, asphere |
| 2 | 3.709 | 0.1 | air |  |
| 3 | 7.536 | 0.36 | 1.5346 / 56.27 | element 2 |
| 4 | -9.351 | 0.134 | air | asphere |
| 5 | -9.705 | 0.355 | 1.6349 / 23.89 | element 3, asphere |
| 6 | 7.046 | 0.4 | air | asphere |
| 7 | 14.839 | 0.4 | 1.6349 / 23.89 | element 4, asphere |
| 8 | 5.138 | 0.22 | air | asphere |
| 9 | 3.328 | 0.533 | 1.5346 / 56.27 | element 5, asphere |
| 10 | -2.22 | 0.488 | air | asphere |
| 11 | -3.528 | 0.41 | 1.5346 / 56.27 | element 6, asphere |
| 12 | 2.029 | 0.21 | air | asphere |
| 13 | infinity | 0.1 | 1.5168 / 64.19 |  |
| 14 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.316839 | 0 | -1.96032E-02 | 0 | 1.73124E-02 | 0 | -1.00213E-01 | 0 |
| 4 | 0 | 0 | -6.08055E-03 | 0 | -5.58489E-02 | 0 | -8.06192E-02 | 0 |
| 5 | 13.014 | 1.77935E-02 | -4.26499E-02 | -1.21022E-01 | 7.02528E-01 | -1.54637E+00 | 1.34423E+00 | -5.09146E-01 |
| 6 | 0 | 2.29128E-02 | -2.66675E-02 | 5.72215E-03 | 3.42813E-02 | 5.2091E-02 | -1.2255E-02 | -2.33072E-01 |
| 7 | 23.746 | -1.13057E-02 | -9.50721E-02 | -7.42136E-02 | 1.58359E-01 | 1.04369E-01 | -3.18413E-01 | 2.16049E-01 |
| 8 | 0 | -2.25512E-02 | -2.44682E-01 | 1.34087E-01 | -2.5195E-02 | -8.90434E-03 | 2.88665E-02 | 7.37149E-03 |
| 9 | 0 | -4.04801E-02 | -6.95076E-02 | 5.8534E-02 | -5.50717E-02 | 2.23923E-03 | 1.18396E-02 | 1.06772E-02 |
| 10 | 0 | -4.12267E-02 | 1.44475E-01 | 1.47376E-02 | -3.04612E-02 | -5.56214E-03 | 7.2552E-04 | 1.57601E-03 |
| 11 | -0.689277 | -1.8048E-01 | 9.71981E-02 | 4.45443E-03 | 1.65896E-03 | -1.43203E-03 | -4.41256E-04 | -3.62954E-05 |
| 12 | -72.6036 | 2.11306E-01 | -3.58989E-01 | 2.2283E-01 | -5.03009E-02 | -6.26272E-03 | 3.08856E-03 | 3.77928E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.3068E-01 | 0 | -9.28132E-02 |
| 4 | 8.94223E-02 | 0 | -4.21942E-02 |
| 5 | 1.05387E-01 | 0 | 0 |
| 6 | 2.09899E-01 | 0 | 0 |
| 7 | -5.69763E-02 | 0 | 0 |
| 8 | -1.21255E-02 | 0 | 0 |
| 9 | -5.1006E-03 | -3.34381E-03 | 1.36607E-03 |
| 10 | 7.89481E-04 | -6.95023E-06 | -1.89818E-04 |
| 11 | -2.19269E-05 | 0 | 0 |
| 12 | -1.54655E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.708 | mm | 0.0148 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
