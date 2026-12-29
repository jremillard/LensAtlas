# Camera lens, 5 elements, 100 mm, f/3.3

- lens: US6600610B2/embodiment-4
- source: US6600610B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.3
- half_field_deg: 26.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Standard photographic lens". It has 5
elements and 4 aspheric surfaces. The focal length is 100 mm at f/3.3, with a half field of 26.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.2976 | 2.573 | 1.51823 / 59 | element 1 |
| 2 | 33.1904 | 4.6789 | air |  |
| 3 | 29.5255 | 10.0729 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 239.8455 | 24.5198 | air | asphere |
| 5 | infinity | 12.8646 | air | stop |
| 6 | -24.3565 | 2.7793 | 1.58364 / 30.3 | element 3, asphere |
| 7 | -214.4481 | 0.0417 | air | asphere |
| 8 | 380.3019 | 10.2916 | 1.713 / 53.9 | element 4 |
| 9 | -30.779 | 0.4528 | air |  |
| 10 | 39.2748 | 9.7256 | 1.834 / 37.2 | element 5 |
| 11 | 34.0952 | 87.036692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.218177 | 5.278E-08 | -6.4942E-11 | 1.1524E-14 | 3.1907E-19 |
| 4 | -0.037907 | -4.8155E-07 | -1.8429E-10 | -4.6357E-15 | 2.3947E-20 |
| 6 | 0.427746 | 4.1511E-07 | -4.2052E-10 | 4.9474E-15 | 1.1689E-19 |
| 7 | 0.079983 | 3.1771E-06 | -3.6556E-10 | -2.1068E-15 | 9.2389E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 87.037 | mm | 0.348 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
