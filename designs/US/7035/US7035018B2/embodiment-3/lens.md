# Miniature camera lens, 2 elements, 3.511 mm

- lens: US7035018B2/embodiment-3
- source: US7035018B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.511
- f_number: not given
- half_field_deg: 24.9
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.511 mm, with a half field of 24.9 degrees.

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
- Half field: 24.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.907 | 1.446 | 1.5882 / 30.3 | element 1, asphere |
| 2 | 0.916 | 0.64 | air | asphere |
| 3 | 15.44 | 1.8 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.202 | 3.396263 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.4806 | 4.4652E-02 | -4.2233E-02 | 8.915E-02 | 2.43E-02 | -5.8971E-02 | -2.1577E-02 | 4.896E-02 |
| 2 | -0.66693 | -1.693E-02 | 1.0489E-01 | 2.1199E-01 | 1.5427E-01 | -3.1592E-03 | -1.9482E-02 | -1.0399E-01 |
| 3 | -0.46721 | -6.5629E-03 | 2.1026E-02 | -3.8065E-02 | -2.7992E-02 | 1.7587E-01 | 4.7165E-02 | -1.1334E-01 |
| 4 | -1.57548 | 3.9246E-02 | -1.0912E-01 | -3.0394E-02 | -9.5139E-03 | 1.0001E-01 | 1.0582E-03 | -1.1699E-01 |

| surface | A10 |
|---|---|
| 1 | -1.4784E-02 |
| 2 | -9.3179E-03 |
| 3 | -3.8551E-02 |
| 4 | 5.7569E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.511 | mm | 0.014 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.541 | mm | 0.0523 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.268 | mm | 0.0181 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
