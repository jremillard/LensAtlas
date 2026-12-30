# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US4690517A/embodiment-3
- source: US4690517A
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nippon Kogaku K. K. from the patent "Retrofocus type wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.824 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.34 | 22.06 | 1.58913 / 61.2 | element 1 |
| 2 | 409.746 | 0.49 | air |  |
| 3 | 127.456 | 4.412 | 1.80518 / 25.4 | element 2 |
| 4 | 52.943 | 16.667 | air |  |
| 5 | 98.876 | 4.412 | 1.713 / 54 | element 3 |
| 6 | 49.861 | 17.158 | air |  |
| 7 | 441.194 | 15.197 | 1.74 / 28.3 | element 4 |
| 8 | -105.396 | 6.373 | 1.7481 / 52.3 | element 5 |
| 9 | 52.453 | 25.001 | 1.62004 / 36.3 | element 6 |
| 10 | -980.431 | 0.98 | air |  |
| 11 | 149.516 | 17.648 | 1.62004 / 36.3 | element 7 |
| 12 | -490.215 | 6.373 | air |  |
| 13 | -378.198 | 17.648 | 1.6172 / 54 | element 8 |
| 14 | -79.366 | 17.648 | air |  |
| 15 | -110.298 | 17.158 | 1.78797 / 47.5 | element 9 |
| 16 | -78.434 | 5.392 | 1.7847 / 26.1 | element 10 |
| 17 | 229.911 | 4.902 | air |  |
| 18 | -441.194 | 13.236 | 1.56384 / 60.8 | element 11 |
| 19 | -80.886 | 0.49 | air |  |
| 20 | 416.683 | 13.726 | 1.59319 / 67.9 | element 12 |
| 21 | -149.978 | 188.821497 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 188.8 | mm | 0.755 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop lies directly in front of the seventh component, the cemented
  one, without a distance. Here it is put in the middle of that space.
