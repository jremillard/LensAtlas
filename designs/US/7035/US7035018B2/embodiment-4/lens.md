# Miniature camera lens, 2 elements, 3.557 mm

- lens: US7035018B2/embodiment-4
- source: US7035018B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.557
- f_number: not given
- half_field_deg: 24.5
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.557 mm, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.828 | 1.463 | 1.5882 / 30.3 | element 1, asphere |
| 2 | 0.913 | 0.64 | air | asphere |
| 3 | 20.594 | 1.804 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.197 | 3.27631 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1206 | 4.7658E-02 | -3.6093E-02 | 8.2307E-02 | 2.25E-02 | -5.409E-02 | -2.0351E-02 | 4.6071E-02 |
| 2 | -0.55701 | -1.5844E-02 | 1.0349E-01 | 1.9962E-01 | 1.5382E-01 | -7.811E-04 | -1.8925E-02 | -9.8146E-02 |
| 3 | -0.46292 | -5.683E-03 | 1.5128E-02 | -4.5319E-02 | -2.6563E-02 | 1.8788E-01 | 4.7467E-02 | -1.1904E-01 |
| 4 | -1.56434 | 4.2729E-02 | -1.0897E-01 | -3.0891E-02 | -9.4932E-03 | 9.8223E-02 | 9.2038E-04 | -1.1675E-01 |

| surface | A10 |
|---|---|
| 1 | -1.3528E-02 |
| 2 | -8.8412E-03 |
| 3 | -3.9775E-02 |
| 4 | 5.7088E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.557 | mm | 0.0142 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.612 | mm | 0.0609 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.28 | mm | 0.0182 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
