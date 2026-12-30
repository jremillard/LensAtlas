# Camera lens, 11 elements, 200 mm, f/2

- lens: US4176913A/embodiment-3
- source: US4176913A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Telephoto lens with large relative aperture".
It has 11 elements with spherical surfaces only. The focal length is 200 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 380 | 10.5 | 1.62041 / 60.3 | element 1 |
| 2 | -638 | 0.3 | air |  |
| 3 | 115 | 15.5 | 1.50032 / 81.9 | element 2 |
| 4 | -939 | 1.8 | air |  |
| 5 | -498.693 | 5 | 1.75692 / 31.7 | element 3 |
| 6 | 230.784 | 1 | air |  |
| 7 | 175 | 11 | 1.50032 / 81.9 | element 4 |
| 8 | 5631.099 | 36.739 | air |  |
| 9 | -384 | 7.5 | 1.79504 / 28.4 | element 5 |
| 10 | -127 | 2.6 | 1.4645 / 65.8 | element 6 |
| 11 | 269 | 21.4 | air |  |
| 12 | -164.945 | 3.4 | 1.4645 / 65.8 | element 7 |
| 13 | 69.014 | 21.791 | air |  |
| 14 | 170 | 6.5 | 1.6935 / 53.6 | element 8 |
| 15 | -131.7 | 2 | air |  |
| 16 | -205.621 | 2 | 1.59507 / 35.6 | element 9 |
| 17 | 64.2 | 11 | 1.6968 / 55.6 | element 10 |
| 18 | -194.1 | 22 | air |  |
| 19 | -127.991 | 3 | 1.4645 / 65.8 | element 11 |
| 20 | -258.054 | 64.060136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
