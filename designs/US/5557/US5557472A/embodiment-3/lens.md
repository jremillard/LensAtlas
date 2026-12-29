# Camera lens, 8 elements, 12.3 mm, f/0.82

- lens: US5557472A/embodiment-3
- source: US5557472A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 0.82
- half_field_deg: 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and one aspheric surface. The focal length is 12.3 mm at f/0.82, with a half field
of 19.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.02 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.568 | 5.52 | 1.834 / 37.2 | element 1 |
| 2 | -793.963 | 0.42 | air |  |
| 3 | 68.425 | 2.05 | 1.48749 / 70.2 | element 2 |
| 4 | 22.481 | 1.73 | air |  |
| 5 | -2053.281 | 2.48 | 1.51633 / 64.1 | element 3 |
| 6 | 8.157 | 4.12 | air |  |
| 7 | -7.569 | 2.97 | 1.84666 / 23.9 | element 4 |
| 8 | -11.432 | 4.04 | air |  |
| 9 | -42.945 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 17.629 | 8.62 | 1.741 / 52.7 | element 6 |
| 11 | -19.861 | 0.1 | air |  |
| 12 | 15.682 | 10 | 1.51633 / 64.1 | element 7 |
| 13 | -285.637 | 2.05 | air |  |
| 14 | 16.798 | 6.12 | 1.59015 / 61.4 | element 8, asphere |
| 15 | -99.641 | 5 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 |  |
| 17 | infinity | -0.008081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -4.7153E-05 | -3.9021E-07 | 6.1389E-10 | -4.1184E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: a diaphragm stands between the front and the rear lens group.
