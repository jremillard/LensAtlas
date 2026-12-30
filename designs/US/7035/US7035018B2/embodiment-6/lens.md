# Miniature camera lens, 2 elements, 3.492 mm

- lens: US7035018B2/embodiment-6
- source: US7035018B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.492
- f_number: not given
- half_field_deg: 25.4
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.492 mm, with a half field of 25.4 degrees.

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
- Half field: 25.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83 | 1.313 | 1.5882 / 30.3 | element 1, asphere |
| 2 | 0.885 | 0.64 | air | asphere |
| 3 | 15.351 | 1.8 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.209 | 3.512227 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6428 | 3.9129E-02 | -2.836E-02 | 6.9559E-02 | 2.0032E-02 | -4.4209E-02 | -1.8287E-02 | 4.0964E-02 |
| 2 | -0.5114 | -1.6235E-02 | 9.6419E-02 | 1.583E-01 | 1.5402E-01 | 2.5003E-02 | -1.5848E-02 | -7.1903E-02 |
| 3 | -0.46308 | -1.2792E-02 | 1.9965E-02 | -2.9523E-02 | -2.8771E-02 | 1.641E-01 | 4.6923E-02 | -1.0575E-01 |
| 4 | -1.84622 | 2.8343E-02 | -1.073E-01 | -4.0223E-02 | -9.5209E-03 | 1.0368E-01 | 1.3585E-03 | -1.1584E-01 |

| surface | A10 |
|---|---|
| 1 | -1.27E-02 |
| 2 | -6.9291E-03 |
| 3 | -3.7356E-02 |
| 4 | 5.6025E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.492 | mm | 0.014 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.01 | mm | 0.0481 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.277 | mm | 0.0182 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
