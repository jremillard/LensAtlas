# Wide-angle lens, 14 elements, 14.35 mm, f/2.8

- lens: US4431273A/embodiment-1
- source: US4431273A
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.35
- f_number: 2.8
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide
angle lens system". It has 14 elements and one aspheric surface. The focal length is 14.35 mm at
f/2.8, with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.25 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.55 | 10 | 1.6031 / 60.7 | element 1, asphere |
| 2 | 72.5 | 0.15 | air |  |
| 3 | 37.93 | 3.1 | 1.6968 / 55.5 | element 2 |
| 4 | 19.76 | 11.61 | air |  |
| 5 | 34.65 | 1.7 | 1.6968 / 55.5 | element 3 |
| 6 | 18.98 | 5.63 | air |  |
| 7 | 36.67 | 1.3 | 1.7725 / 49.8 | element 4 |
| 8 | 18.39 | 5.98 | air |  |
| 9 | infinity | 1.8 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.8 | air |  |
| 11 | -605.88 | 1.5 | 1.6968 / 55.5 | element 5 |
| 12 | 14.82 | 7.42 | 1.6034 / 38 | element 6 |
| 13 | -42.7 | 0.5 | air |  |
| 14 | 25.4 | 0.9 | 1.7725 / 49.8 | element 7 |
| 15 | 13.65 | 1.14 | air |  |
| 16 | 16.78 | 6 | 1.5112 / 51 | element 8 |
| 17 | -2302.13 | 2.5 | air |  |
| 18 | 1037.13 | 5.4 | 1.5112 / 51 | element 9 |
| 19 | -44.79 | 0.2 | air |  |
| 20 | 140.52 | 5.4 | 1.699 / 31.1 | element 10 |
| 21 | -18.65 | 2.15 | 1.5955 / 39.2 | element 11 |
| 22 | 51.92 | 1 | air |  |
| 23 | -168.6 | 0.8 | 1.9229 / 20.9 | element 12 |
| 24 | 28.89 | 5.1 | 1.4875 / 70.1 | element 13 |
| 25 | -18.84 | 0.15 | air |  |
| 26 | -528.51 | 2.75 | 1.7725 / 49.8 | element 14 |
| 27 | -35.09 | 36.744035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.4564E-07 | 1.1836E-09 | -8.4905E-13 | 2.9939E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.35 | mm | 0.0574 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the third lens, L7, and the fourth lens, L8, of the rear
  group The middle of the space is taken.
