# Eyepiece, 4 elements, 10.001 mm

- lens: US5875057A/embodiment-1
- source: US5875057A
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.001
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Minolta Co., Ltd. from the patent "Eyepiece lens system". It has 4 elements and 2
aspheric surfaces. The focal length is 10.001 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 11 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 4.5 | 1.4914 / 57.8 | element 1 |
| 2 | -11.76 | 0.2 | air |  |
| 3 | -43 | 3.5 | 1.4914 / 57.8 | element 2 |
| 4 | -13 | 0.2 | air |  |
| 5 | 14 | 7.5 | 1.713 / 53.9 | element 3 |
| 6 | -12.43 | 1.5 | 1.84666 / 23.8 | element 4 |
| 7 | 22.26 | 2.780265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 2 | -0.9 | -0.00000015 |
| 4 | -1.12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.001 | mm | 0.04 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the pupil of the eye, at the printed eye relief d0 = 11.
