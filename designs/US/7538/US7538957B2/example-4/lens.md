# Telephoto lens, 16 elements, 779.9 mm, f/5.8

- lens: US7538957B2/example-4
- source: US7538957B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 779.9
- f_number: 5.8
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographing optical system and image
pickup apparatus including the same". It has 16 elements with spherical surfaces only. The focal
length is 779.9 mm at f/5.8, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | 202.538 | 17.54 | 1.43387 / 95.1 | element 1 |
| 4 | -704.267 | 17.33 | air |  |
| 5 | 149.89 | 15.83 | 1.43387 / 95.1 | element 2 |
| 6 | 4124.923 | 8 | air |  |
| 7 | -1173.087 | 4.8 | 1.816 / 46.6 | element 3 |
| 8 | 378.882 | 49.4 | air |  |
| 9 | 69.074 | 12.07 | 1.43387 / 95.1 | element 4 |
| 10 | 161.842 | 0.15 | air |  |
| 11 | 84.635 | 5.5 | 1.6968 / 55.5 | element 5 |
| 12 | 54.469 | 93.13 | air |  |
| 13 | 330.881 | 2.6 | 1.84666 / 23.9 | element 6 |
| 14 | -121.723 | 1.98 | 1.834 / 37.2 | element 7 |
| 15 | 71.949 | 31.99 | air |  |
| 16 | infinity | 12 | air | stop |
| 17 | 83.527 | 1.4 | 1.84666 / 23.9 | element 8 |
| 18 | 42.483 | 5.3 | 1.51742 / 52.4 | element 9 |
| 19 | -98.44 | 1.93 | air |  |
| 20 | 123.042 | 3.87 | 1.7495 / 35.3 | element 10 |
| 21 | -63.148 | 1.1 | 1.72916 / 54.7 | element 11 |
| 22 | 84.43 | 2.03 | air |  |
| 23 | -84.492 | 1.1 | 1.83481 / 42.7 | element 12 |
| 24 | 117.356 | 1.75 | air |  |
| 25 | 135.24 | 3.8 | 1.6398 / 34.5 | element 13 |
| 26 | -120.129 | 1.1 | 1.713 / 53.9 | element 14 |
| 27 | -275.296 | 26.41 | air |  |
| 28 | 180.067 | 7.11 | 1.51633 / 64.1 | element 15 |
| 29 | -37.42 | 1 | 1.43875 / 95 | element 16 |
| 30 | -1396.987 | 9.93 | air |  |
| 31 | infinity | 2.65 | 1.51633 / 64.1 |  |
| 32 | infinity | 119.279625 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 779.9 | mm | 3.12 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 119.29 | mm | 0.477 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
