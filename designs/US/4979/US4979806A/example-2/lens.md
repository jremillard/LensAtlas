# Projection lens, 12 elements, 34.9 to 67.1 mm, f/8.4

- lens: US4979806A/example-2
- source: US4979806A
- example: Example 2 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.9 to 67.1
- f_number: 8.4
- magnification: 1/13.5 to 1/29.5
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
| 1 | 67.1 | 988.6 | 8.4 | 2.2 | 8.9 | 20.52 | -0.0002072132 |
| 2 | 49 | 1007.5 | 8.4 | 11.57 | 4.77 | 15.28 | 6.80647e-05 |
| 3 | 34.9 | 1046 | 8.4 | 20.86 | 5.8 | 4.96 | 4.8902e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.8 | 1.721 / 33.4 | element 1 |
| 2 | -20.59 | 0.1 | air |  |
| 3 | infinity | 1 | 1.781 / 44.6 | element 2 |
| 4 | 44.78 | 1 | air |  |
| 5 | -13.52 | 1 | 1.717 / 47.9 | element 3 |
| 6 | -57.41 | 0.1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 28.57 | 7.2 | 1.4931 / 83.6 | element 4 |
| 9 | -28.57 | 2 | air |  |
| 10 | -18.11 | 2 | 1.8052 / 25.5 | element 5 |
| 11 | -28 | 0.2 | air |  |
| 12 | 34.78 | 7.2 | 1.5891 / 61.1 | element 6 |
| 13 | -34.78 | 0.2 | air |  |
| 14 | 22.12 | 4.8 | 1.5168 / 64.2 | element 7 |
| 15 | 230.5 | 1.5 | air |  |
| 16 | -38.3 | 3.1 | 1.805 / 41 | element 8 |
| 17 | 16.3 | 3.8 | air |  |
| 18 | 49.46 | 3.9 | 1.6477 / 33.9 | element 9 |
| 19 | -49.46 | d19 | air |  |
| 20 | -23.61 | 3.3 | 1.7725 / 49.8 | element 10 |
| 21 | 40.85 | 2.1 | air |  |
| 22 | 35.33 | 5.1 | 1.6195 / 43.1 | element 11 |
| 23 | -62.93 | d23 | air |  |
| 24 | infinity | 3 | 1.5168 / 64.2 | element 12 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.1 | mm | 0.268 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects microfilm onto a screen. It is given here with the light from the screen to the
  film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. They give magnifications that agree with
  the printed range of about 1/13 to 1/27.
- The table was read by an AI from the text of the patent and traced before it was taken.
