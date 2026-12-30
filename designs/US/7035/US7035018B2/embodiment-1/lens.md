# Miniature camera lens, 2 elements, 3.56 mm

- lens: US7035018B2/embodiment-1
- source: US7035018B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: not given
- half_field_deg: 24.3
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 3.56 mm, with a half field of 24.3 degrees.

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
| 1 | 1.826 | 1.35 | 1.5882 / 30.3 | element 1, asphere |
| 2 | 0.905 | 0.64 | air | asphere |
| 3 | infinity | 1.82 | 1.51081 / 56 | element 2, asphere |
| 4 | -1.189 | 3.569543 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.8304 | 5.1141E-02 | -4.6602E-02 | 1.0395E-01 | 2.5686E-02 | -7.0754E-02 | -2.2701E-02 | 5.8308E-02 |
| 2 | -0.70195 | -2.984E-02 | 1.0717E-01 | 2.3612E-01 | 1.5508E-01 | -9.1903E-03 | -2.0684E-02 | -1.1611E-01 |
| 3 | 0 | 7.6045E-02 | -1.8015E-01 | 8.6859E-02 | -3.7293E-04 | 2.1642E-01 | 3.9442E-02 | -2.0113E-01 |
| 4 | -1.19276 | 6.6141E-02 | -1.1463E-01 | -1.8584E-02 | -1.3183E-02 | 9.2156E-02 | 4.7593E-03 | -1.1001E-01 |

| surface | A10 |
|---|---|
| 1 | -1.8145E-02 |
| 2 | -1.0287E-02 |
| 3 | -4.4642E-02 |
| 4 | 5.1449E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.678 | mm | 0.0534 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.328 | mm | 0.0186 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
