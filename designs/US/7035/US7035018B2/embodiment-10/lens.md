# Miniature camera lens, 2 elements, 3.44 mm

- lens: US7035018B2/embodiment-10
- source: US7035018B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: not given
- half_field_deg: 26.4
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.44 mm, with a half field of 26.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.37 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 26.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.677 | 1.4 | 1.51081 / 56 | element 1, asphere |
| 2 | 0.849 | 0.74 | air | asphere |
| 3 | 6.736 | 2.5 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.32 | 3.168173 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68976 | 0 | 1.2252E-02 | 0 | 6.5989E-03 | 0 | -8.5156E-04 | 0 |
| 2 | -0.57835 | 0 | 4.3969E-02 | 0 | -3.1032E-02 | 0 | 1.2315E-02 | 0 |
| 3 | -0.10543 | -3.3934E-02 | 1.1795E-02 | 8.9719E-02 | -4.4529E-02 | -5.0655E-02 | 4.0216E-02 | 1.3023E-02 |
| 4 | -3.8135 | -4.0823E-02 | -6.8014E-02 | -3.1499E-02 | -9.0281E-03 | 6.2662E-02 | 2.0031E-03 | -4.4122E-02 |

| surface | A10 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | -1.2253E-02 |
| 4 | 1.7012E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.848 | mm | 0.0628 | printed | lens table of Embodiment 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.415 | mm | 0.0193 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
