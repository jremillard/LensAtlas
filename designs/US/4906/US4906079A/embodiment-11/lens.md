# Zoom lens, 11 elements, 9.346 to 26.159 mm, f/1.4

- lens: US4906079A/embodiment-11
- source: US4906079A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.346 to 26.159
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.346 to 26.159 mm at f/1.4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d28 |
|---|---|---|---|---|---|---|
| 1 | 9.346 | 1.4 | 0.6 | 0.5 | 17.925 | 0.2275509 |
| 2 | 15.425 | 1.4 | 9.786 | 1.149 | 8.09 | 0.2274055 |
| 3 | 26.159 | 1.4 | 17.693 | 0.5 | 0.832 | 0.2275535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8695 | 1.7 | 1.84666 / 23.78 | element 1 |
| 2 | 20.5387 | 0.7 | air |  |
| 3 | 22.6921 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 945.2768 | d4 | air |  |
| 5 | 76.0628 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 9.6436 | 4.3 | air |  |
| 7 | -22.5195 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 39.8671 | d8 | air |  |
| 9 | 23.2241 | 2.8 | 1.84666 / 23.78 | element 5 |
| 10 | -109.9618 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -49.9601 | 2.7 | 1.834 / 37.16 | element 6 |
| 13 | -30.5607 | 0.15 | air |  |
| 14 | 26.3497 | 3 | 1.6968 / 55.52 | element 7 |
| 15 | -55.5503 | 1 | air |  |
| 16 | -20.068 | 1.2 | 1.84666 / 23.78 | element 8 |
| 17 | -99.7302 | 4.3077 | air |  |
| 18 | 420.838 | 1.2 | 1.84666 / 23.78 | element 9 |
| 19 | 27.6042 | 1.2 | air |  |
| 20 | 2221.2367 | 4 | 1.6968 | element 10 |
| 21 | -19.5206 | 0.15 | air |  |
| 22 | 22.5048 | 4.2 | 1.6968 / 55.52 | element 11 |
| 23 | -52.3526 | 5 | air |  |
| 24 | infinity | 8.9 | 1.51633 / 64.15 |  |
| 25 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 26 | infinity | 1.5 | air |  |
| 27 | infinity | 1.3 | 1.51633 / 64.15 |  |
| 28 | infinity | d28 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.346 | mm | 0.0374 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 26.159 | mm | 0.105 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.02 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
