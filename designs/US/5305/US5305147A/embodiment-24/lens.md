# Eyepiece, 4 elements, 1 mm, f/1.99

- lens: US5305147A/embodiment-24
- source: US5305147A
- example: Embodiment 24, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 54.6055 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.0985.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1094 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0328 | air |  |
| 3 | infinity | 0.1302 | air | stop |
| 4 | 0.7148 | 0.2794 | 1.74063 / 38.66 | element 1 |
| 5 | -4.1529 | 0.1588 | air |  |
| 6 | -0.7011 | 0.021 | 1.78472 / 30.16 | element 2, asphere |
| 7 | 0.5091 | 0.2485 | 1.62691 / 53.71 | element 3 |
| 8 | -0.8309 | 0.1918 | air |  |
| 9 | 6.2047 | 0.2702 | 1.5868 / 52.34 | element 4, asphere |
| 10 | -0.8147 | 0.2244 | air |  |
| 11 | infinity | 0.1094 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.0547486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 8.6909E-01 | -3.0035E+01 | 4.8596E+02 |
| 9 | 0 | -3.271E+00 | 1.0877E+02 | -2.0495E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the fiber bundle; the printed object distance is on the eye side.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
