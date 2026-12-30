# Eyepiece, 3 elements, 1 mm, f/2

- lens: US5305147A/embodiment-2
- source: US5305147A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 3 elements and one aspheric surface. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.8649 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.094.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.128 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0384 | air |  |
| 3 | infinity | 0.128 | air | stop |
| 4 | 0.4171 | 0.2212 | 1.72916 / 54.68 | element 1 |
| 5 | 22.4138 | 0.0344 | air |  |
| 6 | -1.5753 | 0.1836 | 1.68893 / 31.08 | element 2 |
| 7 | 0.2829 | 0.328 | air |  |
| 8 | 0.3641 | 0.3838 | 1.741 / 52.68 | element 3, asphere |
| 9 | 1.3769 | 0.192 | air |  |
| 10 | infinity | 0.128 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.035707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | -1.6534E+00 | -1.4418E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
