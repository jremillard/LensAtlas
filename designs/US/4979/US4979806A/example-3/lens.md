# Projection lens, 11 elements, 34.8 to 66.7 mm, f/8.3

- lens: US4979806A/example-3
- source: US4979806A
- example: Example 3 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.8 to 66.7
- f_number: 8.3
- magnification: 1/13.1 to 1/28.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 34.8 to 66.7 mm at f/8.3. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 66.7 | 960.2 | 8.3 | 2.2 | 8.9 | 20.4 | 0.0002853931 |
| 2 | 48.8 | 978.2 | 8.3 | 11.43 | 5.14 | 14.92 | -9.36201e-05 |
| 3 | 34.8 | 999.9 | 8.3 | 20.34 | 5.81 | 5.35 | -2.04905e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.33 | 1.8 | 1.6734 / 29.3 | element 1 |
| 2 | -17.05 | 1.5 | air |  |
| 3 | -16.53 | 1 | 1.7545 / 51.6 | element 2 |
| 4 | -87.43 | 0.1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 28.49 | 7.2 | 1.4931 / 83.6 | element 3 |
| 7 | -28.75 | 1.9 | air |  |
| 8 | -18.11 | 2 | 1.8052 / 25.5 | element 4 |
| 9 | -27.71 | 0.2 | air |  |
| 10 | 33.94 | 7.2 | 1.5891 / 61.1 | element 5 |
| 11 | -33.95 | 0.2 | air |  |
| 12 | 24.26 | 4.8 | 1.5168 / 64.2 | element 6 |
| 13 | -1354.41 | 1.35 | air |  |
| 14 | -33.59 | 3.1 | 1.805 / 41 | element 7 |
| 15 | 17.69 | 3.8 | air |  |
| 16 | 53.48 | 3.9 | 1.6477 / 33.9 | element 8 |
| 17 | -52.22 | d17 | air |  |
| 18 | -24.73 | 3.3 | 1.7725 / 49.8 | element 9 |
| 19 | 34.47 | 2.1 | air |  |
| 20 | 33.19 | 5.1 | 1.6195 / 43.1 | element 10 |
| 21 | -91.15 | d21 | air |  |
| 22 | infinity | 3 | 1.5168 / 64.2 | element 11 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.7 | mm | 0.267 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 48.8 | mm | 0.195 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the last row of this table. The glass plate of 3.0 mm in front of the film is
  taken from Examples 1, 2 and 4; with it the magnifications agree.
- The lens projects microfilm onto a screen. It is given here with the light from the screen to the
  film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. They give magnifications that agree with
  the printed range of about 1/13 to 1/27.
- The table was read by an AI from the text of the patent and traced before it was taken.
