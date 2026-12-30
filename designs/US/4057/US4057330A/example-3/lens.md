# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4057330A/example-3
- source: US4057330A
- example: Example 3, in text.md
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
| 1 | 41.407 | 5.407 | 1.60881 / 58.9 | element 1 |
| 2 | 288.507 | 0.444 | air |  |
| 3 | 28 | 9.63 | 1.60881 / 58.9 | element 2 |
| 4 | 59.138 | 2.074 | air |  |
| 5 | 191.111 | 3.481 | 1.91761 / 21.4 | element 3 |
| 6 | -68.889 | 1.111 | 1.80518 / 25.5 | element 4 |
| 7 | 20.221 | 18 | air |  |
| 8 | 76.296 | 1.63 | 1.72825 / 28.3 | element 5 |
| 9 | 1750.37 | 51.944226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
