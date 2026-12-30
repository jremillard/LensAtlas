# Miniature camera lens, 2 elements, 3.502 mm

- lens: US7035018B2/embodiment-8
- source: US7035018B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.502
- f_number: not given
- half_field_deg: 25.4
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.502 mm, with a half field of 25.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.36 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.755 | 1.252 | 1.51081 / 56 | element 1, asphere |
| 2 | 0.765 | 0.72 | air | asphere |
| 3 | 14.255 | 1.569 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.204 | 3.866671 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6697 | 7.7091E-02 | -4.467E-02 | 4.0361E-02 | 3.0812E-02 | -2.1599E-02 | -2.596E-02 | 3.6207E-02 |
| 2 | -0.918723 | 2.2646E-03 | 8.4954E-02 | 2.9418E-01 | 1.7764E-01 | 2.3714E-01 | -7.5347E-04 | 2.3446E-02 |
| 3 | -0.45929 | -3.2058E-02 | 4.0273E-02 | 5.6469E-03 | -3.2772E-02 | 1.2351E-01 | 4.574E-02 | -7.9573E-02 |
| 4 | -0.67999 | 6.6189E-02 | -1.0887E-01 | 2.2345E-02 | -5.9145E-03 | 7.9221E-02 | -5.4006E-03 | -1.3107E-01 |

| surface | A10 |
|---|---|
| 1 | -1.185E-02 |
| 2 | -1.3245E-03 |
| 3 | -3.0961E-02 |
| 4 | 7.8518E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.502 | mm | 0.014 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.641 | mm | 0.0371 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.252 | mm | 0.018 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
