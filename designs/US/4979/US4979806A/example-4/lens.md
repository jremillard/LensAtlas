# Projection lens, 12 elements, 35.5 to 75.3 mm, f/9.1

- lens: US4979806A/example-4
- source: US4979806A
- example: Example 4 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 35.5 to 75.3
- f_number: 9.1
- magnification: 1/12.5 to 1/33.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 35.5 to 75.3 mm at f/9.1. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d7 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 75.3 | 1047.5 | 9.1 | 0.54 | 6.49 | 26.2 | 8.85842e-05 |
| 2 | 52.5 | 1092.5 | 9.1 | 11.7 | 3.01 | 18.52 | -8.47992e-05 |
| 3 | 35.5 | 1209.6 | 9.1 | 22.95 | 5.14 | 5.14 | 3.57816e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.31 | 1.9 | 1.6129 / 37 | element 1 |
| 2 | -32.37 | 0.1 | air |  |
| 3 | 99.92 | 1 | 1.7725 / 49.8 | element 2 |
| 4 | 32.16 | 1 | air |  |
| 5 | -18.68 | 1 | 1.7545 / 51.6 | element 3 |
| 6 | -124.18 | 0.1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 30.05 | 7 | 1.4931 / 83.6 | element 4 |
| 9 | -30.72 | 2 | air |  |
| 10 | -19.85 | 2.14 | 1.8052 / 25.5 | element 5 |
| 11 | -31.94 | 0.2 | air |  |
| 12 | 29.87 | 7 | 1.5168 / 64.2 | element 6 |
| 13 | -39.98 | 0.2 | air |  |
| 14 | 19.15 | 6 | 1.5168 / 64.2 | element 7 |
| 15 | 1350.69 | 1.39 | air |  |
| 16 | -51.89 | 2.51 | 1.7856 / 42.8 | element 8 |
| 17 | 13.32 | 3 | air |  |
| 18 | 34.57 | 2.81 | 1.62 / 36.3 | element 9 |
| 19 | -93.34 | d19 | air |  |
| 20 | -18.7 | 2.19 | 1.7725 / 49.8 | element 10 |
| 21 | 61.43 | 2.7 | air |  |
| 22 | 43.22 | 4.29 | 1.6195 / 43.1 | element 11 |
| 23 | -46.32 | d23 | air |  |
| 24 | infinity | 3 | 1.5168 / 64.2 | element 12 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.3 | mm | 0.301 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 52.5 | mm | 0.21 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 35.5 | mm | 0.142 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects microfilm onto a screen. It is given here with the light from the screen to the
  film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. They give magnifications that agree with
  the printed range of about 1/13 to 1/27.
- The table was read by an AI from the text of the patent and traced before it was taken.
