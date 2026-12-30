# Miniature camera lens, 5 elements, 3.764 mm

- lens: US10795131B2/embodiment-1
- source: US10795131B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.764
- f_number: not given
- half_field_deg: 40.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.764 mm,
with a half field of 40.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.425 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 2.09.
- Half field: 40.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.366 | 0.644 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.196 | 0.087 | air | asphere |
| 3 | 207.43 | 0.224 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 6.774 | 0.416 | air | asphere |
| 5 | -6.738 | 0.287 | 2.024 / 20.41 | element 3, asphere |
| 6 | -8.711 | 0.382 | air | asphere |
| 7 | -6.426 | 0.668 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.068 | 0.351 | air | asphere |
| 9 | -2.853 | 0.326 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.672 | 0.355 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.021616 | -9.4865E-03 | 6.5316E-02 | -2.0828E-01 | 3.8728E-01 | -4.5318E-01 | 3.0489E-01 | -1.0069E-01 |
| 2 | -63.284 | 5.828E-03 | -1.9769E-01 | 7.026E-01 | -1.5121E+00 | 1.9264E+00 | -1.3249E+00 | 3.6438E-01 |
| 3 | 18.928 | -3.4721E-02 | 1.0746E-01 | 1.847E-02 | -8.4651E-02 | 6.3894E-02 | 1.4414E-02 | -2.2456E-02 |
| 4 | 38.587 | -3.393E-02 | 7.7021E-01 | -3.5924E+00 | 1.1116E+01 | -1.9657E+01 | 1.8607E+01 | -7.3403E+00 |
| 5 | 57.823 | -1.6947E-01 | 3.251E-01 | -1.8875E+00 | 6.2661E+00 | -1.1787E+01 | 1.1775E+01 | -4.8342E+00 |
| 6 | 4.1063 | -1.2699E-01 | -2.166E-02 | 1.7877E-01 | -4.257E-01 | 4.8609E-01 | -2.4066E-01 | 3.5584E-02 |
| 7 | -7.5393 | -5.5422E-02 | 6.9091E-02 | -8.6864E-02 | 6.9872E-02 | -2.7921E-02 | 5.2749E-03 | -3.7854E-04 |
| 8 | -0.99982 | 1.8181E-01 | -1.4754E-01 | 1.1314E-01 | -4.9372E-02 | 1.2515E-02 | -1.7694E-03 | 1.0782E-04 |
| 9 | -14.655 | -6.6916E-02 | 2.251E-02 | -3.102E-03 | 3.9483E-04 | -6.7559E-05 | 7.6757E-06 | -3.3873E-07 |
| 10 | -12.475 | -6.3494E-02 | 2.5645E-02 | -8.9726E-03 | 1.9996E-03 | -2.7736E-04 | 2.16E-05 | -6.8477E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.764 | mm | 0.0151 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent. The table gives 3.773 mm with the d line indices; the printed 3.764 mm fits light of about
  550 nm, for which the index is higher, and the printed focal lengths of the lenses differ in the
  same way.
