# Telephoto lens, 3 elements, 100 mm, f/4.6

- lens: US5764425A/embodiment-5
- source: US5764425A
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.6
- half_field_deg: 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/4.6, with a half field of 10.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4784 | 5.1667 | 1.6228 / 57.03 | element 1 |
| 2 | -84.2205 | 1.1667 | 1.80384 / 33.89 | element 2 |
| 3 | 79.1257 | 16.6667 | air |  |
| 4 | infinity | 12.5 | air | stop |
| 5 | infinity | 8.25 | air |  |
| 6 | -9.7885 | 4.75 | 1.51823 / 58.9 | element 3 |
| 7 | -12.2447 | 43.9054 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 43.905 | mm | 0.176 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
