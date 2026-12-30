# Miniature camera lens, 2 elements, 3.522 mm

- lens: US7035018B2/embodiment-7
- source: US7035018B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.522
- f_number: not given
- half_field_deg: 23.8
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.522 mm, with a half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.963 | 1.303 | 1.51081 / 56 | element 1, asphere |
| 2 | 1.772 | 0.64 | air | asphere |
| 3 | -5.772 | 1.8 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.264 | 3.803809 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.6975 | -1.2903E-02 | 5.4551E-03 | 8.995E-02 | 2.2003E-02 | -9.214E-02 | -2.6381E-02 | 8.6464E-02 |
| 2 | -3.5477 | 7.1546E-02 | 4.9232E-02 | 1.647E-01 | 1.6786E-01 | 7.2101E-02 | -2.1522E-02 | -1.7903E-01 |
| 3 | -0.50949 | 2.4192E-02 | 4.3368E-02 | -1.7516E-01 | -3.8254E-02 | 1.7462E-01 | 5.6349E-02 | 9.0302E-02 |
| 4 | -1.79911 | -1.4205E-03 | -1.1747E-01 | 3.6261E-02 | -1.6848E-02 | 5.1346E-02 | 6.104E-03 | -9.1029E-02 |

| surface | A10 |
|---|---|
| 1 | -2.9474E-02 |
| 2 | -1.819E-02 |
| 3 | -4.5034E-03 |
| 4 | 4.6436E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.522 | mm | 0.0141 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -13.637 | mm | 0.109 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.789 | mm | 0.0223 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
