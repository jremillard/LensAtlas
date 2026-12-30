# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4338001A/embodiment-1
- source: US4338001A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Telephoto lens system". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 6.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.95 | 6.667 | 1.50032 / 81.9 | element 1 |
| 2 | -78.333 | 1.111 | air |  |
| 3 | -76.698 | 2.056 | 1.7495 / 35 | element 2 |
| 4 | 207.222 | 3.056 | air |  |
| 5 | 43.208 | 5.111 | 1.65844 / 50.8 | element 3 |
| 6 | 134.444 | 50.667 | air |  |
| 7 | -19.462 | 1.111 | 1.51823 / 59 | element 4 |
| 8 | -305.556 | 0.056 | air |  |
| 9 | 122.222 | 2.222 | 1.79668 / 45.4 | element 5 |
| 10 | -89.522 | 22.87059 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
