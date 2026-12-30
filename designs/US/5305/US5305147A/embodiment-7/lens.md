# Eyepiece, 4 elements, 1 mm, f/2

- lens: US5305147A/embodiment-7
- source: US5305147A
- example: Embodiment 7, in text.md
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
has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.779 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.094.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0383 | air |  |
| 3 | infinity | 0.1278 | air | stop |
| 4 | 0.4931 | 0.3834 | 1.7725 / 49.66 | element 1, asphere |
| 5 | -1.8279 | 0.0414 | air |  |
| 6 | -0.7719 | 0.1655 | 1.78472 / 25.71 | element 2 |
| 7 | 0.2936 | 0.0675 | air |  |
| 8 | 0.7293 | 0.1192 | 1.4645 / 65.94 | element 3, asphere |
| 9 | 0.3209 | 0.3175 | 1.72 / 46.03 | element 4 |
| 10 | -0.67 | 0.1917 | air |  |
| 11 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.0639879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -7.9526E-02 | 5.5132E-01 | 0 |
| 8 | 0 | -2.271E+00 | -2.7438E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the fiber bundle; the printed object distance is on the eye side.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
