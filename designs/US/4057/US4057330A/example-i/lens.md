# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4057330A/example-i
- source: US4057330A
- example: Example I, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system having large relative aperture
and long focus". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 9.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.444 | 5.407 | 1.6031 / 65.41 | element 1 |
| 2 | 289.58 | 0.444 | air |  |
| 3 | 30.222 | 9.63 | 1.6031 / 65.41 | element 2 |
| 4 | 67.912 | 2.074 | air |  |
| 5 | 173.333 | 3.481 | 1.69895 / 30 | element 3 |
| 6 | -40.741 | 1.111 | 1.68893 / 31.1 | element 4 |
| 7 | 19.884 | 30 | air |  |
| 8 | 62.222 | 1.63 | 1.7495 / 35 | element 5 |
| 9 | 195.494 | 42.263133 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
