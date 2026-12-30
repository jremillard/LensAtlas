# Eyepiece, 4 elements, 1 mm, f/2

- lens: US5305147A/embodiment-4
- source: US5305147A
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 4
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
has 4 elements and one aspheric surface. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.786 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.094.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0383 | air |  |
| 3 | infinity | 0.1278 | air | stop |
| 4 | 0.5566 | 0.3263 | 1.6968 / 56.49 | element 1, asphere |
| 5 | -1.6432 | 0.0498 | air |  |
| 6 | -1.9278 | 0.2739 | 1.71736 / 29.51 | element 2 |
| 7 | 0.2558 | 0.1191 | air |  |
| 8 | 0.5213 | 0.3053 | 1.72916 / 54.68 | element 3 |
| 9 | -0.2884 | 0.0622 | 1.53113 / 62.44 | element 4 |
| 10 | -1.716 | 0.1917 | air |  |
| 11 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.056714 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | -3.7644E-01 | -1.8355E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
