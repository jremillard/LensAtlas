# Camera lens, 12 elements, 38.804 mm, f/4.3

- lens: US5880892A/table-3
- source: US5880892A
- example: Table 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.804
- f_number: 4.3
- half_field_deg: 29.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length lens system". It has 12
elements with spherical surfaces only. The focal length is 38.804 mm at f/4.3, with a half field of
29.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.145 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.4129 | 4.2698 | 1.48749 / 70.45 | element 1 |
| 2 | -37.9306 | 1.3814 | 1.84666 / 23.83 | element 2 |
| 3 | -63.2599 | 1.6326 | air |  |
| 4 | -30.9582 | 1.0047 | 1.835 / 42.97 | element 3 |
| 5 | 20.5865 | 1.0047 | air |  |
| 6 | 18.8731 | 2.6372 | 1.78472 / 25.7 | element 4 |
| 7 | -47.1212 | 0.5023 | air |  |
| 8 | -20.6854 | 1.0047 | 1.835 / 42.97 | element 5 |
| 9 | -135.8101 | 4.3754 | air |  |
| 10 | 323.8179 | 2.0093 | 1.48749 / 70.45 | element 6 |
| 11 | -19.4306 | 2.5316 | air |  |
| 12 | infinity | 2.2605 | air | stop |
| 13 | 27.6565 | 4.3953 | 1.48749 / 70.45 | element 7 |
| 14 | -12.2958 | 1.2558 | 1.84666 / 23.83 | element 8 |
| 15 | -22.8266 | 18.6826 | air |  |
| 16 | -49.9703 | 3.014 | 1.84666 / 23.83 | element 9 |
| 17 | -20.6312 | 1.2583 | air |  |
| 18 | -26.6528 | 1.2583 | 1.788 / 47.5 | element 10 |
| 19 | -65.6297 | 3.9296 | air |  |
| 20 | -14.9671 | 1.507 | 1.788 / 47.5 | element 11 |
| 21 | -64.1269 | 2.5116 | air |  |
| 22 | -51.9711 | 1.0047 | 1.62041 / 60.35 | element 12 |
| 23 | -157.248 | 5.020646 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8039 | mm | 0.155 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 5.0227 | mm | 0.0201 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 15, 21 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
