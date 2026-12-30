# Camera lens, 9 elements, 200 mm, f/2

- lens: US4176913A/embodiment-1
- source: US4176913A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 200
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Telephoto lens with large relative aperture".
It has 9 elements with spherical surfaces only. The focal length is 200 mm at f/2. The table gives
it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 |
|---|---|---|---|
| 1 | infinity | 40.673 | 22.201 |
| 2 | 2086.4 | 57.673 | 5.201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.5 | 14 | 1.50032 / 81.9 | element 1 |
| 2 | -491.363 | 0.3 | air |  |
| 3 | 112.869 | 15.5 | 1.50032 / 81.9 | element 2 |
| 4 | -610 | 0.65 | air |  |
| 5 | -483 | 5 | 1.7552 / 27.5 | element 3 |
| 6 | 432.252 | d6 | air |  |
| 7 | -393 | 7.5 | 1.79504 / 28.4 | element 4 |
| 8 | -125 | 2.6 | 1.4645 / 65.8 | element 5 |
| 9 | 330 | 21.5 | air |  |
| 10 | -161.181 | 3.4 | 1.4645 / 65.8 | element 6 |
| 11 | 64.939 | d11 | air |  |
| 12 | 138.5 | 7 | 1.6968 / 55.6 | element 7 |
| 13 | -184 | 2 | 1.69895 / 30 | element 8 |
| 14 | 184 | 7 | 1.6968 / 55.6 | element 9 |
| 15 | -132.984 | 95.268131 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0064 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 6, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
