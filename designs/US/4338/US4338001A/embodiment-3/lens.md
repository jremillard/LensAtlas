# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4338001A/embodiment-3
- source: US4338001A
- example: Embodiment 3, in text.md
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
| 1 | 52.332 | 6.667 | 1.50032 / 81.9 | element 1 |
| 2 | -75 | 1.056 | air |  |
| 3 | -72.222 | 1.944 | 1.7495 / 35 | element 2 |
| 4 | 194.444 | 0.333 | air |  |
| 5 | 41.056 | 5.167 | 1.61484 / 51.1 | element 3 |
| 6 | 151.922 | 49.389 | air |  |
| 7 | -18.333 | 1.667 | 1.5168 / 64.2 | element 4 |
| 8 | -333.611 | 0.056 | air |  |
| 9 | 91.672 | 1.667 | 1.79631 / 40.8 | element 5 |
| 10 | -131.287 | 22.277037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
