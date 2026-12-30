# Optical disc lens or collimator, 6 elements, 3.707 mm, f/2.2

- lens: US9285568B2/example-4
- source: US9285568B2
- example: Example 4, in text.md
- type: optical disc lens or collimator
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.707
- f_number: 2.2
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by SONY CORPORATION from the patent "Image pickup lens and image
pickup unit". It has 6 elements and 10 aspheric surfaces. The focal length is 3.707 mm at f/2.2,
with a half field of 38.09 degrees.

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
- Half field: 38.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.753 | 0.391 | 1.7292 / 54.67 | element 1 |
| 2 | 25.723 | 0.02 | air |  |
| 3 | infinity | 0.06 | air | stop in the patent, stop |
| 4 | -4.742 | 0.36 | 1.5346 / 56.27 | 3 in the patent, element 2, asphere |
| 5 | -9.827 | 0.1 | air | 4 in the patent, asphere |
| 6 | -10.601 | 0.355 | 1.6349 / 23.89 | 5 in the patent, element 3, asphere |
| 7 | 5.483 | 0.4 | air | 6 in the patent, asphere |
| 8 | 20.281 | 0.4 | 1.6349 / 23.89 | 7 in the patent, element 4, asphere |
| 9 | 7.842 | 0.22 | air | 8 in the patent, asphere |
| 10 | 7.355 | 0.533 | 1.5346 / 56.27 | 9 in the patent, element 5, asphere |
| 11 | -2.035 | 0.488 | air | 10 in the patent, asphere |
| 12 | -10.366 | 0.41 | 1.5346 / 56.27 | 11 in the patent, element 6, asphere |
| 13 | 2 | 0.21 | air | 12 in the patent, asphere |
| 14 | infinity | 0.1 | 1.5168 / 64.19 | 13 in the patent |
| 15 | infinity | 0.477 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 7.7948E-02 | 0 | -3.7785E-02 | 0 | -1.17689E-02 | 0 |
| 5 | 0 | 0 | 8.77678E-02 | 0 | -2.13554E-01 | 0 | 7.48617E-02 | 0 |
| 6 | 13.014 | 3.58061E-02 | -8.02881E-02 | -1.34255E-01 | 7.12303E-01 | -1.54372E+00 | 1.24896E+00 | -4.5037E-01 |
| 7 | 0 | 9.3581E-03 | 2.38979E-03 | 2.82698E-02 | -2.46342E-02 | -4.77219E-03 | 6.28359E-02 | -8.88808E-02 |
| 8 | 23.746 | -2.23484E-02 | -2.25735E-02 | -9.11016E-02 | 1.17035E-01 | 6.9786E-02 | -2.79319E-01 | 2.68061E-01 |
| 9 | 0 | -1.70804E-02 | -1.3996E-01 | 8.52358E-02 | -6.60252E-02 | -4.4585E-03 | 4.34865E-02 | 1.00852E-02 |
| 10 | 0 | -3.1829E-02 | -1.71876E-02 | 5.00797E-02 | -7.96515E-02 | -6.28448E-03 | 1.44384E-02 | 1.50789E-02 |
| 11 | 0 | -5.83969E-02 | 1.71229E-01 | -9.3216E-03 | -2.98684E-02 | -3.76838E-04 | 2.59425E-03 | 1.34832E-03 |
| 12 | -0.689277 | -2.17538E-01 | 1.05269E-01 | 7.7058E-03 | -3.02378E-03 | -1.8117E-03 | -4.38299E-05 | 7.99037E-05 |
| 13 | -72.6036 | 2.21088E-01 | -4.34577E-01 | 2.94851E-01 | -7.16751E-02 | -1.04597E-02 | 4.934E-03 | 8.03016E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 4 | 9.03224E-03 | 0 | 0 |
| 5 | -9.97996E-02 | 0 | 1.28218E-01 |
| 6 | 1.67867E-01 | 0 | 0 |
| 7 | 7.97601E-02 | 0 | 0 |
| 8 | -9.82551E-02 | 0 | 0 |
| 9 | -1.46625E-02 | 0 | 0 |
| 10 | -2.51534E-03 | -3.02634E-03 | 2.8196E-04 |
| 11 | 1.62483E-04 | -2.62157E-04 | 1.018E-05 |
| 12 | 1.1772E-05 | 0 | 0 |
| 13 | -2.78185E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.707 | mm | 0.0148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
