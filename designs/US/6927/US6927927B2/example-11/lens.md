# Miniature camera lens, 3 elements, 3.467 mm, f/2.8

- lens: US6927927B2/example-11
- source: US6927927B2
- example: Example 11, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.467
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.467 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.2725 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.914 | 1.633 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 2.253 | 0.545 | air | asphere |
| 3 | infinity | 0.3 | air | stop |
| 4 | 5.484 | 2.097 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.992 | 0.1 | air | asphere |
| 6 | 6.928 | 0.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.261 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.702295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.505E-02 | 1.7624E-03 | -2.8942E-04 | 1.5435E-04 |
| 2 | 0 | 1.2063E-01 | 5.3318E-02 | -3.4519E-02 | 1.536E-01 |
| 4 | 0 | 2.1812E-02 | 1.3669E-02 | 8.9058E-03 | -1.0085E-02 |
| 5 | -0.89031 | 1.3179E-01 | -8.7983E-02 | 3.9597E-02 | -5.1378E-03 |
| 6 | 0 | -9.8804E-02 | 2.5381E-02 | -4.1254E-03 | -7.4291E-04 |
| 7 | -6 | -6.9548E-02 | 2.7279E-02 | -7.6305E-03 | 7.3965E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.467 | mm | 0.0139 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: for surface 4 the text prints "A13 = -0.10085 x 10^-1" where the other surfaces have A10.
  It is taken as A10.
