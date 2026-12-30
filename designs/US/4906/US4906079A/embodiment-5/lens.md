# Zoom lens, 9 elements, 9.291 to 26.234 mm, f/2

- lens: US4906079A/embodiment-5
- source: US4906079A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.291 to 26.234
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 9.291 to 26.234 mm at f/2. The table gives 3 positions.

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

| position | focal length | F-number | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 9.291 | 2 | 0.6 | 0.501 | 16.712 | 0.2455874 |
| 2 | 15.52 | 2 | 9.247 | 1.21 | 7.356 | 0.2457057 |
| 3 | 26.234 | 2 | 16.481 | 0.5 | 0.832 | 0.2455539 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8234 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.6794 | 0.57 | air |  |
| 3 | 20.0086 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 177.862 | d4 | air |  |
| 5 | 33.4039 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.6186 | 3.5 | air |  |
| 7 | -18.3635 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 38.2427 | d8 | air |  |
| 9 | 22.4777 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -128.121 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 21.4125 | 7.0026 | 1.834 / 37.16 | element 6 |
| 13 | -19.9397 | 0.4 | air |  |
| 14 | -11.5463 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 24.2984 | 1.9619 | air |  |
| 16 | 197.3237 | 4 | 1.6968 / 55.52 | element 8 |
| 17 | -13.1165 | 0.15 | air |  |
| 18 | 34.9126 | 2.9 | 1.6968 / 55.52 | element 9 |
| 19 | -34.9024 | 1 | air |  |
| 20 | infinity | 12 | 1.51633 / 64.15 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 6 | 1.54771 / 62.83 |  |
| 23 | infinity | 2.5 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.234 | mm | 0.105 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0075 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
