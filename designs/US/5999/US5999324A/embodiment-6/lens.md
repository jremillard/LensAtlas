# Camera lens, 9 elements, 27.8 mm, f/3.1

- lens: US5999324A/embodiment-6
- source: US5999324A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.8
- f_number: 3.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 9 elements with spherical surfaces only. The
focal length is 27.8 mm at f/3.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.591 | 1.3 | 1.4931 / 83.58 | element 1 |
| 2 | -207.339 | 0.1 | air |  |
| 3 | 8.737 | 1.4 | 1.4931 / 83.58 | element 2 |
| 4 | 34.207 | 0.1 | air |  |
| 5 | 7.341 | 1.1 | 1.72 / 52.14 | element 3 |
| 6 | 15.351 | 0.3 | air |  |
| 7 | 23.959 | 0.8 | 1.721 / 33.4 | element 4 |
| 8 | 4.826 | 2 | air |  |
| 9 | infinity | 1.9 | air | stop |
| 10 | 59.048 | 1.1 | 1.7552 / 27.51 | element 5 |
| 11 | -12.134 | 0.45 | 1.72 / 50.31 | element 6 |
| 12 | 11.119 | 1 | air |  |
| 13 | 16.168 | 0.45 | 1.58144 / 40.89 | element 7 |
| 14 | 7.363 | 5 | air |  |
| 15 | 9.974 | 1.1 | 1.48749 / 70.44 | element 8 |
| 16 | -35.92 | 2 | air |  |
| 17 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.2 | air |  |
| 19 | infinity | 0.8 | 1.7545 / 51.57 | element 9 |
| 20 | -33.333 | 0.400878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.8 | mm | 0.111 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
