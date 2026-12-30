# Miniature camera lens, 6 elements, 2.98 mm, f/2.8

- lens: US8310767B2/embodiment-8
- source: US8310767B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.8
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.98 mm at f/2.8, with a
half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5047 | 0.391 | 1.53 / 55.8 | element 1, asphere |
| 2 | -19.429014 | 0.028 | air | asphere |
| 3 | infinity | 0.028 | air | stop |
| 4 | 6.753888 | 0.26 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.289442 | 0.169 | air | asphere |
| 6 | 2.814621 | 0.306 | 1.632 / 23.4 | element 3, asphere |
| 7 | 3.0921 | 0.144 | air | asphere |
| 8 | -15.082925 | 0.26 | 1.634 / 23.8 | element 4, asphere |
| 9 | 5.558032 | 0.075 | air | asphere |
| 10 | -3.041968 | 0.641 | 1.53 / 55.8 | element 5, asphere |
| 11 | -0.590767 | 0.051 | air | asphere |
| 12 | 6.666667 | 0.45 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.684798 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -12.5748 | 3.463E-01 | -9.14399E-01 | 7.91985E-01 | -3.66895E-01 | -1.21704E+00 | 1.14894E+00 |
| 2 | 0 | -3.82174E-01 | 1.01579E+00 | -2.29154E+00 | 1.87988E+00 | -1.34071E+00 | 2.13374E+00 |
| 4 | 0 | -2.94827E-01 | 1.91318E+00 | -3.3155E+00 | -9.69656E-01 | 1.32826E+01 | -9.63036E+00 |
| 5 | -34.9889 | 6.18229E-02 | 9.29861E-02 | 1.4834E-01 | -2.65811E+00 | 9.49359E-01 | 0 |
| 6 | -57.3913 | -2.10456E-01 | -5.57438E-01 | -3.45765E-01 | -9.35451E-01 | -4.99355E+00 | 0 |
| 7 | -11.2299 | -2.86225E-01 | -6.25401E-02 | 2.55897E-01 | -2.47447E+00 | 3.35996E+00 | 2.1871E-01 |
| 8 | 0 | -5.43903E-01 | 5.01595E-01 | -1.24179E+00 | 3.47946E+00 | -2.55661E+00 | 0 |
| 9 | 0 | -4.13614E-01 | 5.99205E-01 | -8.919E-01 | 1.20125E+00 | -6.38884E-01 | 0 |
| 10 | -99 | -3.20941E-01 | 8.93865E-01 | -1.28159E+00 | 1.22158E+00 | -5.76235E-01 | 7.26787E-02 |
| 11 | -3.3053 | -3.84285E-01 | 4.30413E-01 | -4.28367E-01 | 5.03876E-01 | -1.88479E-01 | 0 |
| 12 | 0 | -2.65504E-01 | 1.09656E-01 | 2.93056E-02 | -5.56308E-02 | 2.4353E-02 | -3.53819E-03 |
| 13 | -6.42494 | -1.98873E-01 | 1.34427E-01 | -6.96573E-02 | 2.26517E-02 | -4.30663E-03 | 3.5625E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
