# Miniature camera lens, 2 elements, 3.496 mm

- lens: US7035018B2/embodiment-5
- source: US7035018B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.496
- f_number: not given
- half_field_deg: 24.3
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.496 mm, with a half field of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.32 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.863 | 1.424 | 1.5882 / 30.3 | element 1, asphere |
| 2 | 0.878 | 0.64 | air | asphere |
| 3 | 14.865 | 1.8 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.191 | 3.442803 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.8623 | 4.5018E-02 | -3.28E-02 | 6.4917E-02 | 2.1694E-02 | -3.654E-02 | -1.924E-02 | 3.3575E-02 |
| 2 | -0.49432 | -1.3519E-02 | 9.7673E-02 | 1.6792E-01 | 1.5435E-01 | 2.4024E-02 | -1.6113E-02 | -7.4627E-02 |
| 3 | -0.46291 | -1.5669E-02 | 1.9077E-02 | -2.7094E-02 | -2.8172E-02 | 1.6645E-01 | 4.6708E-02 | -1.1026E-01 |
| 4 | -1.81849 | 2.7577E-02 | -1.0761E-01 | -4.0127E-02 | -9.5906E-03 | 1.0324E-01 | 1.3059E-03 | -1.164E-01 |

| surface | A10 |
|---|---|
| 1 | -9.3497E-03 |
| 2 | -7.1457E-03 |
| 3 | -3.7819E-02 |
| 4 | 5.6422E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.496 | mm | 0.014 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.08 | mm | 0.0486 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.244 | mm | 0.018 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
