# Miniature camera lens, 6 elements, 2.97 mm, f/3

- lens: US8310767B2/embodiment-4
- source: US8310767B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 3
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.97 mm at f/3, with a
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
| 1 | 1.616811 | 0.359 | 1.544 / 55.9 | element 1, asphere |
| 2 | 15.103118 | 0.044 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 6.674665 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.711021 | 0.066 | air | asphere |
| 6 | 5.045327 | 0.3 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.560225 | 0.212 | air | asphere |
| 8 | 12.744354 | 0.26 | 1.634 / 23.8 | element 4, asphere |
| 9 | 3.299779 | 0.125 | air | asphere |
| 10 | -5.083431 | 0.658 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.652865 | 0.121 | air | asphere |
| 12 | -10.653382 | 0.363 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.856067 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.4551 | 3.7726E-01 | -8.68073E-01 | 9.27643E-01 | -2.11991E-01 | -1.18004E+00 | 1.92217E+00 |
| 2 | 0 | -3.63454E-01 | 1.08829E+00 | -2.68557E+00 | 2.27172E+00 | -2.3409E+00 | 2.35176E+01 |
| 4 | 0 | -3.50275E-01 | 1.54881E+00 | -1.918E+00 | -9.86526E-01 | 4.31588E+00 | -1.51135E+01 |
| 5 | -3.05562 | -8.40076E-03 | -1.09377E-02 | 2.41985E-02 | 2.69982E-01 | -3.71826E-01 | 0 |
| 6 | 2.18637 | 5.72407E-03 | 8.04536E-03 | -1.60284E-02 | -1.76529E-01 | 2.05019E-01 | 0 |
| 7 | 14.8693 | -2.35008E-01 | 4.97493E-01 | 1.12714E-01 | -2.05486E+00 | 3.24235E+00 | -1.53416E+00 |
| 8 | 0 | -5.83783E-01 | 2.47327E-01 | -1.52682E+00 | 3.4585E+00 | -1.96437E+00 | 0 |
| 9 | 0 | -4.27941E-01 | 4.6461E-01 | -9.45441E-01 | 1.1978E+00 | -6.08548E-01 | 0 |
| 10 | -88.8118 | -4.15507E-01 | 9.33213E-01 | -1.28187E+00 | 1.21224E+00 | -5.67406E-01 | 6.7663E-02 |
| 11 | -2.9878 | -3.4875E-01 | 3.92467E-01 | -4.43618E-01 | 5.18385E-01 | -1.87327E-01 | 0 |
| 12 | 0 | -1.33841E-01 | 8.8775E-02 | 1.5181E-02 | -6.13613E-02 | 2.85923E-02 | -3.81936E-03 |
| 13 | -7.2812 | -1.79577E-01 | 1.28566E-01 | -6.95145E-02 | 2.26651E-02 | -4.28691E-03 | 3.40896E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0147 mm, and at least 0.0237 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
