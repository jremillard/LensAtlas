# Camera lens, 6 elements, 24 mm, f/4

- lens: US5671080A/embodiment-7
- source: US5671080A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system scanning with a
mirror for electronic image pickup apparatus". It has 6 elements with spherical surfaces only. The
focal length is 24 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, real image height in mm, in y: 5.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.3 | air | stop |
| 2 | 12.2339 | 2.5 | 1.804 / 46.57 | element 1 |
| 3 | -12.2339 | 0.01 | air |  |
| 4 | -12.0048 | 0.8 | 1.53256 / 45.91 | element 2 |
| 5 | 12.0048 | 3.6474 | air |  |
| 6 | -5.938 | 0.8 | 1.801 / 34.97 | element 3 |
| 7 | 29.7515 | 0.4688 | air |  |
| 8 | 20.3173 | 4.5 | 1.60311 / 60.7 | element 4 |
| 9 | -7.7736 | 0.15 | air |  |
| 10 | 83.4852 | 2.9 | 1.67003 / 47.25 | element 5 |
| 11 | -11.0129 | 0.46 | air |  |
| 12 | -8.5224 | 0.9 | 1.883 / 40.78 | element 6 |
| 13 | -16.2604 | 2 | air |  |
| 14 | infinity | 4.63 | 1.54771 / 62.83 |  |
| 15 | infinity | 2.1 | 1.5242 / 70.2 |  |
| 16 | infinity | 8 | 1.51633 / 64.15 |  |
| 17 | infinity | 5 | air |  |
| 18 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 19 | infinity | 1.400135 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the image height IH = 5.4 mm.
- A turning mirror in front of the lens moves the picture over the sensor.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
