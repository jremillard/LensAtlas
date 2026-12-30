# Projection lens, 12 elements, 34.9 to 67.1 mm, f/8.4

- lens: US4979806A/example-1
- source: US4979806A
- example: Example 1 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.9 to 67.1
- f_number: 8.4
- magnification: 1/13.3 to 1/29
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 34.9 to 67.1 mm at f/8.4. The table gives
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
| 1 | 67.1 | 979.2 | 8.4 | 2.2 | 8.9 | 19.8 | -8.40418e-05 |
| 2 | 49 | 996.2 | 8.4 | 11.33 | 4.55 | 15.02 | -7.062e-05 |
| 3 | 34.9 | 1027.9 | 8.4 | 20.54 | 5.28 | 5.08 | -2.47639e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.1 | 1.8 | 1.6815 / 36.6 | element 1 |
| 2 | -21.54 | 0.1 | air |  |
| 3 | 266.58 | 1 | 1.7725 / 49.8 | element 2 |
| 4 | 39.62 | 1 | air |  |
| 5 | -14.13 | 1 | 1.7545 / 51.6 | element 3 |
| 6 | -62.59 | 0.1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 28.58 | 7.2 | 1.4931 / 83.6 | element 4 |
| 9 | -28.39 | 1.9 | air |  |
| 10 | -18.11 | 2 | 1.8052 / 25.5 | element 5 |
| 11 | -27.7 | 0.2 | air |  |
| 12 | 33.04 | 7.2 | 1.5891 / 61.1 | element 6 |
| 13 | -35.49 | 0.2 | air |  |
| 14 | 21.61 | 4.8 | 1.5168 / 64.2 | element 7 |
| 15 | 550.73 | 1.35 | air |  |
| 16 | -38.4 | 3.1 | 1.805 / 41 | element 8 |
| 17 | 15.77 | 3.8 | air |  |
| 18 | 43.83 | 3.9 | 1.6477 / 33.9 | element 9 |
| 19 | -66.83 | d19 | air |  |
| 20 | -21.92 | 3.3 | 1.7725 / 49.8 | element 10 |
| 21 | 40.93 | 2.1 | air |  |
| 22 | 36.98 | 5.1 | 1.6195 / 43.1 | element 11 |
| 23 | -50.07 | d23 | air |  |
| 24 | infinity | 3 | 1.5168 / 64.2 | element 12 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.1 | mm | 0.268 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r9 = 18.11 mm. It is -18.11 mm, as in Examples 2 and 3: only so the printed focal
  lengths follow.
- The lens projects microfilm onto a screen. It is given here with the light from the screen to the
  film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. They give magnifications that agree with
  the printed range of about 1/13 to 1/27.
- The table was read by an AI from the text of the patent and traced before it was taken.
