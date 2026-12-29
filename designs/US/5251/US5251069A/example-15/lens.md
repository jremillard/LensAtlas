# Camera lens, 2 elements, 3.61 mm, f/4

- lens: US5251069A/example-15
- source: US5251069A
- example: Example 15, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 4
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 2 elements
and 3 aspheric surfaces. The focal length is 3.61 mm at f/4, with a half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.444 | 1.007 | 1.5451 / 54.3 | element 1, asphere |
| 2 | 4.415 | 3.168 | air | asphere |
| 3 | 1.941 | 4.612 | 1.5451 / 54.3 | element 2, asphere |
| 4 | -265.553 | 1.8 | air |  |
| 5 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 6 | infinity | 1.597631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.1032 | 1.02554E-02 | -3.70471E-04 | 9.67851E-06 |
| 2 | 0.6487 | -8.4268E-03 | 1.84347E-03 | -1.10813E-04 |
| 3 | -1.132 | 1.30254E-03 | 8.63731E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop diaphragm on a plane on the image side of the lens. It does not say
  at what distance, so surface 4 next to it is used.
