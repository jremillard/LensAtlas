# Wide-angle lens, 15 elements, 14.35 mm, f/2.8

- lens: US4431273A/embodiment-2
- source: US4431273A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 15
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
angle lens system". It has 15 elements and one aspheric surface. The focal length is 14.35 mm at
f/2.8, with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.25 behind surface 18, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.44 | 10 | 1.6031 / 60.7 | element 1 |
| 2 | 74.7 | 0.15 | air |  |
| 3 | 69.06 | 1 | 1.4901 / 57.9 | element 2, asphere |
| 4 | 46.51 | 2.1 | 1.6935 / 53.4 | element 3 |
| 5 | 23.65 | 9.7 | air |  |
| 6 | 35.73 | 1.7 | 1.6975 / 48.3 | element 4 |
| 7 | 20.19 | 6.5 | air |  |
| 8 | 36.87 | 1.3 | 1.6935 / 53.4 | element 5 |
| 9 | 17.93 | 5.98 | air |  |
| 10 | infinity | 1.5 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | 92.51 | 1.5 | 1.6935 / 53.4 | element 6 |
| 13 | 13.72 | 7.4 | 1.5927 / 35.3 | element 7 |
| 14 | -57.13 | 0.15 | air |  |
| 15 | 36.26 | 0.9 | 1.7725 / 49.8 | element 8 |
| 16 | 11.6 | 1.14 | air |  |
| 17 | 14.6 | 6 | 1.5827 / 46.4 | element 9 |
| 18 | 38595.14 | 2.5 | air |  |
| 19 | 1497.79 | 4 | 1.5927 / 35.3 | element 10 |
| 20 | -13.85 | 1.4 | 1.5891 / 61.1 | element 11 |
| 21 | -28 | 0.15 | air |  |
| 22 | 165.28 | 5.55 | 1.8052 / 25.4 | element 12 |
| 23 | 45.85 | 1.65 | air |  |
| 24 | -65.69 | 0.8 | 1.9229 / 20.9 | element 13 |
| 25 | 38.31 | 5.85 | 1.4875 / 70.1 | element 14 |
| 26 | -16.37 | 0.15 | air |  |
| 27 | 11987.53 | 3.5 | 1.7725 / 49.8 | element 15 |
| 28 | -31.01 | 37.262332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.976E-06 | 1.263E-09 | -2.7537E-12 | 2.4877E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.35 | mm | 0.0574 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the third lens, L7, and the fourth lens, L8, of the rear
  group The middle of the space is taken.
- The numbers are those of claim 12, which repeats Embodiment 2. The claim prints the Abbe number of
  surface 1 as 66.7; Table 2 and the other embodiments have 60.7.
