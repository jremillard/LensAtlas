# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US4451125A/example-4
- source: US4451125A
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 31.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Behind aperture lens system".
It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half
field of 31.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.344 | 9.095 | 1.6968 / 55.5 | element 1 |
| 2 | 60.601 | 2.372 | air |  |
| 3 | 160.358 | 2.3 | 1.7495 / 35.3 | element 2 |
| 4 | 25.995 | 1.415 | air |  |
| 5 | 32.313 | 5.542 | 1.79952 / 42.2 | element 3 |
| 6 | 133.034 | 2.366 | air |  |
| 7 | -73.826 | 2.156 | 1.61293 / 37 | element 4 |
| 8 | 43.996 | 1.117 | air |  |
| 9 | 71.326 | 9.448 | 1.841 / 43.2 | element 5 |
| 10 | -72.183 | 77.108169 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
