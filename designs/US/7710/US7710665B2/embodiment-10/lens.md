# Miniature camera lens, 5 elements, 5.698 mm, f/2.6

- lens: US7710665B2/embodiment-10
- source: US7710665B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.698
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.698 mm at f/2.6, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.658 | 1.4 | 1.583 / 59.5 | element 1, asphere |
| 2 | -5.642 | 0.06 | air | asphere |
| 3 | -77.82 | 1.05 | 1.697 / 55.5 | element 2 |
| 4 | -3.066 | 0.58 | 1.62 / 36.3 | element 3 |
| 5 | 4.093 | 0.51 | air |  |
| 6 | -9.292 | 1.5 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.226 | 0.1 | air | asphere |
| 8 | -6.536 | 0.92 | 1.544 / 56 | element 5, asphere |
| 9 | 1.752 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.1837373 | -3.4599332E-03 | -9.2030773E-04 | -4.3287816E-04 | 6.8456761E-05 | 0 | 0 |
| 2 | 1.7727113 | 4.1786073E-04 | -7.0292578E-04 | -9.7292662E-05 | -3.2420736E-05 | 0 | 0 |
| 6 | -7.265882 | -6.8887015E-03 | 1.318604E-03 | -1.7219797E-03 | 1.4899909E-03 | -2.09438E-04 | 0 |
| 7 | -4.7012515 | -7.1574614E-02 | 2.8612791E-02 | -6.9651667E-03 | 8.0293395E-04 | 4.5481481E-05 | 0 |
| 8 | -321.50306 | -4.3283651E-02 | 2.4446464E-03 | 4.663148E-03 | -1.8592828E-03 | 2.9223668E-04 | -1.6353144E-05 |
| 9 | -7.5054482 | -2.9501822E-02 | 5.4686216E-03 | -6.9626921E-04 | 4.1786279E-05 | -1.0303821E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.698 | mm | 0.0228 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K of surface 1 is printed as "-0.21837373E+0", the exponent is cut off. It must be E+01: real rays
  then meet within 0.003 mm over the whole field.
