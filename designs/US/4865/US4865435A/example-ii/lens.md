# Camera lens, 2 elements, 12 mm, f/1.38

- lens: US4865435A/example-ii
- source: US4865435A
- example: Example II, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.38
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Optical system for rangefinding
devices". It has 2 elements and 3 aspheric surfaces. The focal length is 12 mm at f/1.38.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.75.
- Image plane: the back of the protective glass, where the sensor is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5 | 3.5 | 1.48554 | element 1, asphere |
| 2 | 35.043 | 6.074 | air |  |
| 3 | 3.752 | 1.5 | 1.48554 | element 2, asphere |
| 4 | 2.75 | 2.1 | air | to the image, asphere |
| 5 | infinity | 0.54 | 1.52 | protective glass of the sensor |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.435 | -1.177E-05 | 5.857E-06 | -3.521E-07 | 8.086E-09 |
| 3 | 0 | -3.535E-03 | -2.682E-03 | 1.874E-04 | 1.394E-11 |
| 4 | 0 | -1.411E-02 | -2.221E-03 | -5.625E-09 | -3.768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | lens table of Example II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is for near-infrared light. The wavelength is not printed, and the index 1.48554 is taken
  at the d line here. The picture is a line of light, 3.5 mm long on the sensor.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
