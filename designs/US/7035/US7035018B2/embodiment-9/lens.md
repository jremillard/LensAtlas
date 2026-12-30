# Miniature camera lens, 2 elements, 3.548 mm

- lens: US7035018B2/embodiment-9
- source: US7035018B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.548
- f_number: not given
- half_field_deg: 23.3
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.548 mm, with a half field of 23.3 degrees.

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
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.146 | 1.385 | 1.51081 / 56 | element 1, asphere |
| 2 | 1.724 | 0.64 | air | asphere |
| 3 | -5.403 | 1.5 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.209 | 3.842271 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.021032 | -1.2793E-03 | 2.1796E-02 | 2.5773E-02 | 6.2507E-03 | -2.7119E-02 | -1.0144E-02 | 2.9043E-02 |
| 2 | -3.2717 | 7.9259E-02 | 5.6408E-02 | 8.62E-02 | 1.6915E-01 | 2.281E-01 | 1.446E-03 | 5.1383E-02 |
| 3 | -0.4622 | -6.5331E-03 | 4.7434E-02 | -6.0297E-02 | -4.4922E-02 | 7.1587E-02 | 5.1626E-02 | 6.2409E-02 |
| 4 | -1.24596 | 1.2813E-02 | -1.0474E-01 | 2.9269E-02 | -7.9075E-03 | 4.7515E-02 | -4.123E-03 | -1.0374E-01 |

| surface | A10 |
|---|---|
| 1 | -9.1086E-03 |
| 2 | 1.0557E-03 |
| 3 | -1.3387E-02 |
| 4 | 6.0866E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.548 | mm | 0.0142 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | -11.162 | mm | 0.0893 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.721 | mm | 0.0218 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
