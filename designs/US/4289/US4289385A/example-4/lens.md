# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4289385A/example-4
- source: US4289385A
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic lens with rear
stop diaphragm". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.843 | 9.778 | 1.67 / 57.3 | element 1 |
| 2 | 179.773 | 0.198 | air |  |
| 3 | 33.945 | 15.233 | 1.55963 / 61.1 | element 2 |
| 4 | 82.026 | 2.34 | air |  |
| 5 | 333.433 | 3.412 | 1.76182 / 26.6 | element 3 |
| 6 | 22.06 | 10.79 | air |  |
| 7 | -33.407 | 3.769 | 1.54072 / 47.2 | element 4 |
| 8 | -30.184 | 3.848 | air |  |
| 9 | 50.32 | 6.149 | 1.68893 / 31.1 | element 5 |
| 10 | 201.892 | 48.396799 | air | to the image |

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
- Stop: the text says that it is behind the last lens. Its distance is not printed.
