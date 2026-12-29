# Telephoto lens, 6 elements, 100 mm, f/2.8

- lens: US4274711A/example-2
- source: US4274711A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright photographic lens
system with rear stop diaphragm". It has 6 elements with spherical surfaces only. The focal length
is 100 mm at f/2.8, with a half field of 8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.2262 | 9.3 | 1.5687 / 63.2 | element 1 |
| 2 | -191.1157 | 3.557 | air |  |
| 3 | -116.342 | 1.586 | 1.7282 / 28.5 | element 2 |
| 4 | -1359.9035 | 0.107 | air |  |
| 5 | 47.7816 | 6.395 | 1.5687 / 63.2 | element 3 |
| 6 | 93.2662 | 0.133 | air |  |
| 7 | 27.6468 | 11.352 | 1.5163 / 64.1 | element 4 |
| 8 | 127.9306 | 8.407 | air |  |
| 9 | 134.5698 | 1.612 | 1.6727 / 32.1 | element 5 |
| 10 | 15.9485 | 18.014 | air |  |
| 11 | 35.3386 | 2.691 | 1.8052 / 25.4 | element 6 |
| 12 | 67.7565 | 33.235716 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
