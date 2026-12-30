# Camera lens, 6 elements, 24 mm, f/4

- lens: US5671080A/embodiment-5
- source: US5671080A
- example: Embodiment 5, in text.md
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
| 2 | 11.7378 | 2.6 | 1.788 / 47.38 | element 1 |
| 3 | -11.7378 | 0.8 | 1.53256 / 45.91 | element 2 |
| 4 | 11.7378 | 3.5309 | air |  |
| 5 | -5.7656 | 0.8 | 1.834 / 37.16 | element 3 |
| 6 | 34.3011 | 0.3868 | air |  |
| 7 | 19.9609 | 4.6 | 1.60311 / 60.7 | element 4 |
| 8 | -7.7218 | 0.15 | air |  |
| 9 | 66.9671 | 3 | 1.67003 / 47.25 | element 5 |
| 10 | -11.0553 | 0.5 | air |  |
| 11 | -8.4014 | 0.9 | 1.834 / 37.16 | element 6 |
| 12 | -16.4782 | 2 | air |  |
| 13 | infinity | 4.63 | 1.54771 / 62.83 |  |
| 14 | infinity | 2.1 | 1.5242 / 70.2 |  |
| 15 | infinity | 8 | 1.51633 / 64.15 |  |
| 16 | infinity | 5 | air |  |
| 17 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 18 | infinity | 1.39834 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the image height IH = 5.4 mm.
- A turning mirror in front of the lens moves the picture over the sensor.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
