# Projection lens, 11 elements, 49.86 mm, f/2.8

- lens: US5099361A/embodiment-1
- source: US5099361A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.86
- f_number: 2.8
- half_field_deg: 36.2
- magnification: -0.0592
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 11 elements with spherical surfaces only. The
focal length is 49.86 mm at f/2.8, with a half field of 36.2 degrees. It is used at a magnification
of -0.0592.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 799.8196 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.783 | 8.1 | 1.51825 / 63.8 | element 1 |
| 2 | 961.173 | 5.18 | air |  |
| 3 | 69.975 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 27.036 | 8.97 | air |  |
| 5 | 121.495 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 29.715 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 35.89 | air |  |
| 16 | -68.864 | 2.66 | 1.61075 / 40 | element 9 |
| 17 | 275.832 | 6.11 | air |  |
| 18 | -1075.96 | 10.52 | 1.68083 / 55.1 | element 10 |
| 19 | -88.713 | 0.25 | air |  |
| 20 | 128.275 | 10.01 | 1.7762 / 49.4 | element 11 |
| 21 | -276.533 | 4.7 | air |  |
| 22 | infinity | 41.1 | 1.51825 / 63.8 |  |
| 23 | infinity | 0.04451767 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.86 | mm | 0.199 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the projection magnification 16.89 and counts from the screen. Here it is
  1/-16.89. The object distance and the last thickness are calculated from it.
