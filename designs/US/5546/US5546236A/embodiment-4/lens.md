# Camera lens, 5 elements, 28 mm, f/2.9

- lens: US5546236A/embodiment-4
- source: US5546236A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 2.9
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 5 elements and 3 aspheric surfaces. The focal length is 28 mm at f/2.9, with a half field of
37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.369 | 5 | 1.79952 / 42.24 | element 1, asphere |
| 2 | 43.194 | 1.6 | air |  |
| 3 | 590.244 | 1 | 1.76182 / 26.52 | element 2 |
| 4 | 8.47 | 1.1 | air | asphere |
| 5 | 18.4 | 3.5 | 1.883 / 40.78 | element 3 |
| 6 | -19.719 | 1 | 1.53172 / 48.9 | element 4 |
| 7 | 39.685 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | -20.311 | 1.6 | 1.51633 / 64.15 | element 5 |
| 10 | -10.26 | 18.832962 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.1021 | -2.2172E-05 | -1.608E-07 | -1.9674E-10 |
| 4 | 0.0813 | -2.4969E-05 | -9.3991E-07 | 1.0642E-07 |
| 10 | 0.1596 | -6.3132E-05 | -1.2393E-06 | 6.2992E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 18.8 | mm | 0.0752 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
