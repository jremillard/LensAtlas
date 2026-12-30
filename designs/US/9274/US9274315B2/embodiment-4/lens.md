# Miniature camera lens, 6 elements, 7.15 mm, f/1.85

- lens: US9274315B2/embodiment-4
- source: US9274315B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.15
- f_number: 1.85
- half_field_deg: 34.42
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus including the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 7.15 mm at f/1.85, with a half field of 34.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0275 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.704 | 1.111 | 1.531 / 55.75 | element 1, asphere |
| 3 | 40.296 | 0.055 | air | asphere |
| 4 | infinity | 0.015 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 71.04 | 0.999 | 1.531 / 55.75 | element 2, asphere |
| 7 | -30.226 | 0.218 | air | asphere |
| 8 | -12.454 | 0.45 | 1.651 / 21.54 | element 3, asphere |
| 9 | 19.486 | 0.112 | air | asphere |
| 10 | 5.052 | 0.769 | 1.531 / 55.75 | element 4, asphere |
| 11 | 4.965 | 0.542 | air | asphere |
| 12 | -40.382 | 1.91 | 1.531 / 55.75 | element 5, asphere |
| 13 | -1.842 | 0.292 | air | asphere |
| 14 | infinity | 0 | air |  |
| 15 | -21.292 | 1 | 1.531 / 55.75 | element 6, asphere |
| 16 | 1.907 | 0.527 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.9552E-04 | -2.1858E-04 | -6.6937E-05 | 2.1471E-05 | -5.1922E-06 |
| 3 | 0 | 6.343E-03 | -3.7644E-03 | 7.4794E-04 | -2.6608E-05 | 0 |
| 6 | 0 | 6.343E-03 | -3.7644E-03 | 7.4794E-04 | -2.6608E-05 | 0 |
| 7 | 0 | -1.1406E-02 | -2.2524E-03 | 4.6287E-04 | -2.3269E-05 | 0 |
| 8 | 0 | 1.7339E-03 | -4.0349E-03 | 4.7947E-04 | -2.4385E-06 | 5.5978E-06 |
| 9 | 0 | 6.343E-03 | -2.0212E-03 | 7.6024E-04 | -2.0097E-04 | 2.2942E-05 |
| 10 | 0 | -2.1638E-02 | 1.0071E-03 | 0 | 0 | 0 |
| 11 | 0 | -1.2414E-02 | 0 | 0 | 0 | 0 |
| 12 | 0 | 1.8395E-03 | -2.6981E-03 | 5.5056E-04 | -4.827E-05 | 0 |
| 13 | -5.0867 | -3.0747E-02 | 8.6463E-03 | -1.943E-03 | 2.5498E-04 | -1.1882E-05 |
| 15 | 0 | -2.4814E-02 | 2.531E-03 | -2.8953E-05 | -5.3095E-06 | 1.8505E-07 |
| 16 | -6.4131 | -1.2137E-02 | 1.3061E-03 | -9.131E-05 | 3.2099E-06 | -4.5487E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.15 | mm | 0.0286 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
