# Eyepiece, 4 elements, 9.802 mm

- lens: US5875057A/embodiment-4
- source: US5875057A
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.802
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Minolta Co., Ltd. from the patent "Eyepiece lens system". It has 4 elements and 1
aspheric surface. The focal length is 9.802 mm.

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
| 1 | 34 | 5 | 1.4914 / 57.8 | element 1 |
| 2 | -9.94 | 0.2 | air |  |
| 3 | -30 | 4.5 | 1.5168 / 64.1 | element 2 |
| 4 | -11.2 | 0.2 | air |  |
| 5 | 18 | 7.5 | 1.62041 / 60.3 | element 3 |
| 6 | -11.5 | 1.5 | 1.80518 / 25.4 | element 4 |
| 7 | 50 | 1.89826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 2 | -2.7 | 0.00000194 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.802 | mm | 0.0392 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the pupil of the eye, at the printed eye relief d0 = 11.
