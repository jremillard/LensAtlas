# Eyepiece, 5 elements, 1 mm

- lens: US5305147A/embodiment-14
- source: US5305147A
- example: Embodiment 14, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.3
- half_field_deg: 5.6
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 5 elements and one aspheric surface. The focal length is 1 mm, with a half field of 5.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 54.4863 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6. The patent prints the
  numerical aperture, 0.3, and no F-number.
- Half field: 5.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1092 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0328 | air |  |
| 3 | infinity | 0.1886 | air | stop |
| 4 | -0.5546 | 0.1092 | 1.58215 / 42.09 | element 1 |
| 5 | infinity | 0.4017 | 1.56384 / 60.69 | element 2 |
| 6 | -0.6915 | 1.0115 | air | asphere |
| 7 | 2.1613 | 0.3275 | 1.6968 / 55.52 | element 3 |
| 8 | -3.0779 | 0.0546 | air |  |
| 9 | 0.8343 | 0.4367 | 1.72916 / 54.68 | element 4 |
| 10 | -1.1417 | 0.1092 | 1.76182 / 26.55 | element 5 |
| 11 | 0.638 | 0.5188 | air |  |
| 12 | infinity | 0.1092 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.043808 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.1538E-01 | 2.3258E-01 | 4.0527E-02 | -6.8627E-02 | 6.4654E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
