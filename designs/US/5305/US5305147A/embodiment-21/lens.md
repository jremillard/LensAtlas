# Eyepiece, 4 elements, 1 mm, f/1.984

- lens: US5305147A/embodiment-21
- source: US5305147A
- example: Embodiment 21, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.984
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.984.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 54.522 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.0983.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1093 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0328 | air |  |
| 3 | infinity | 0.1874 | air | stop |
| 4 | 0.5155 | 0.354 | 1.816 / 46.62 | element 1 |
| 5 | 5.9527 | 0.0877 | air |  |
| 6 | -1.46 | 0.1012 | 1.80518 / 25.43 | element 2 |
| 7 | 0.3358 | 0.1917 | air | asphere |
| 8 | 0.9554 | 0.0569 | 1.6398 / 34.48 | element 3, asphere |
| 9 | 0.3868 | 0.2773 | 1.788 / 47.38 | element 4 |
| 10 | -0.6534 | 0.242 | air |  |
| 11 | infinity | 0.1093 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.110062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.0726E+00 | 3.5434E+01 | 1.0294E+04 | -2.9264E+04 |
| 8 | 0 | -7.4764E-01 | 1.6156E+01 | -2.5125E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
