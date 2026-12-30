# Camera lens, 2 elements, 12 mm, f/1.38

- lens: US4865435A/example-iii
- source: US4865435A
- example: Example III, in text.md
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
| 2 | 36.467 | 6.082 | air |  |
| 3 | 3.868 | 1.5 | 1.48554 | element 2, asphere |
| 4 | 2.82 | 2.077 | air | to the image, asphere |
| 5 | infinity | 0.54 | 1.52 | protective glass of the sensor |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4224 | 2.712E-05 | -1.243E-06 | 4.279E-08 | -2.478E-10 |
| 3 | 0 | -4.947E-03 | -1.929E-03 | -5.05E-06 | 2.02E-05 |
| 4 | 0 | -1.693E-02 | -1.345E-03 | -1.626E-08 | -1.226E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | lens table of Example III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is for near-infrared light. The wavelength is not printed, and the index 1.48554 is taken
  at the d line here. The picture is a line of light, 3.5 mm long on the sensor.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
