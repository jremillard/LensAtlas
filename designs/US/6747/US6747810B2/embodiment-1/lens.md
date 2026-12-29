# Camera lens, 4 elements, 6.56 mm, f/4.8

- lens: US6747810B2/embodiment-1
- source: US6747810B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.56
- f_number: 4.8
- half_field_deg: 27.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens having short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 6.56 mm at f/4.8,
with a half field of 27.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.65 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8515 | 1.7 | 1.84666 / 23.8 | element 1 |
| 2 | -13.8515 | 1.3 | air |  |
| 3 | -3.2957 | 0.6 | 1.92286 / 20.9 | element 2 |
| 4 | 11.2147 | 0.03 | air |  |
| 5 | 13.3788 | 3.8 | 1.816 / 46.6 | element 3 |
| 6 | -3.8042 | 0.25 | air |  |
| 7 | 3.85 | 1.5 | 1.4902 / 57.5 | element 4, asphere |
| 8 | 4.25 | 4.4 | air | asphere |
| 9 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.002508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 7 | -5.1004 | -7.4637E-03 | 1.8371E-02 | -3.8733E-03 | -7.4236E-04 | -6.1612E-04 | 4.452E-04 | -5.2655E-05 | -5.8732E-06 |
| 8 | -2.8176024 | -9.873E-03 | 1.7177E-02 | -3.0717E-03 | -1.7903E-03 | -9.0337E-04 | 1.0817E-03 | -2.9701E-04 | 2.5117E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.56 | mm | 0.0262 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens component.
