# Camera lens, 8 elements, 50.5 mm, f/1.46

- lens: US5835286A/embodiment-5
- source: US5835286A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.5
- f_number: 1.46
- half_field_deg: 23.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 8 elements and one aspheric surface. The focal length is 50.5 mm at f/1.46,
with a half field of 23.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.1869 | 1.9 | 1.53113 / 62.44 | element 1, asphere |
| 2 | 37.4228 | 0.1 | air |  |
| 3 | 28.0189 | 11.4661 | 1.80518 / 25.43 | element 2 |
| 4 | 24.3263 | 2.3008 | air |  |
| 5 | 39.6527 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 19.4442 | 7.2822 | 1.618 / 63.39 | element 4 |
| 7 | 127.9057 | 2.746 | air |  |
| 8 | infinity | 2.9687 | air | stop |
| 9 | -103.1902 | 1.9962 | 1.59551 / 39.21 | element 5 |
| 10 | 30.4862 | 5.8361 | 1.7725 / 49.6 | element 6 |
| 11 | -690.9782 | 0.1 | air |  |
| 12 | 74.4967 | 9.1718 | 1.7725 / 49.6 | element 7 |
| 13 | -48.7209 | 22.975 | air |  |
| 14 | -21.984 | 1.9 | 1.48749 / 70.21 | element 8 |
| 15 | -136.2105 | 7.058629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.469E-06 | -5.3788E-09 | 3.4127E-12 | -9.0336E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.5 | mm | 0.202 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
