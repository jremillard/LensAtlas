# Eyepiece, 3 elements, 1 mm, f/2

- lens: US5305147A/embodiment-1
- source: US5305147A
- example: Embodiment 1, in text.md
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

- Object at a distance of 63.9631 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.094.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1282 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0385 | air |  |
| 3 | infinity | 0.1282 | air | stop |
| 4 | 0.3884 | 0.3047 | 1.6583 / 57.33 | element 1, asphere |
| 5 | -1.0356 | 0.0244 | air |  |
| 6 | -0.6795 | 0.0385 | 1.5927 / 35.29 | element 2 |
| 7 | 0.2678 | 0.2901 | air |  |
| 8 | 0.4946 | 0.3845 | 1.79952 / 42.24 | element 3 |
| 9 | 2.2779 | 0.1923 | air |  |
| 10 | infinity | 0.1282 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.028535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | -4.2505E-01 | -3.6369E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
