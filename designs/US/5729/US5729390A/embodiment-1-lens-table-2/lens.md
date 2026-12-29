# Telephoto lens, 4 elements, 100 mm, f/6.4

- lens: US5729390A/embodiment-1-lens-table-2
- source: US5729390A
- example: Embodiment 1 lens table 2, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens system". It
has 4 elements with spherical surfaces only. The focal length is 100 mm at f/6.4, with a half field
of 4.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.82 | 2.254 | 1.43875 / 94.97 | element 1 |
| 2 | -36.83 | 1.252 | air |  |
| 3 | -36.774 | 1.565 | 1.6968 / 55.5 | element 2 |
| 4 | -136.144 | 44.744 | air |  |
| 5 | 134.624 | 1.377 | 1.603 / 65.5 | element 3 |
| 6 | -32.761 | 4.382 | air |  |
| 7 | -25.53 | 0.939 | 1.5213 / 52.6 | element 4 |
| 8 | 864.243 | 54.8421 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
