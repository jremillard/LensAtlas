# Zoom lens, 10 elements, 9.344 to 25.941 mm, f/1.4

- lens: US4906079A/embodiment-9
- source: US4906079A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.344 to 25.941
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9.344 to 25.941 mm at f/1.4. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 9.344 | 1.4 | 0.6 | 0.687 | 16.606 | 0.2491378 |
| 2 | 15.404 | 1.4 | 9.256 | 1.372 | 7.266 | 0.2489011 |
| 3 | 25.941 | 1.4 | 16.561 | 0.5 | 0.832 | 0.2493006 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1655 | 1.75 | 1.84666 / 23.78 | element 1 |
| 2 | 19.4072 | 0.7 | air |  |
| 3 | 21.3479 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 197.0232 | d4 | air |  |
| 5 | 38.6579 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.8816 | 4.2 | air |  |
| 7 | -24.499 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 35.9947 | d8 | air |  |
| 9 | 20.9191 | 2.6 | 1.84666 / 23.78 | element 5 |
| 10 | 928.2106 | d10 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 18.1436 | 6 | 1.7725 / 49.66 | element 6 |
| 13 | -43.3346 | 0.85 | air |  |
| 14 | -17.9866 | 3 | 1.84666 / 23.78 | element 7 |
| 15 | 25.0721 | 2.5792 | air |  |
| 16 | -2771.2828 | 2.7 | 1.6968 / 55.52 | element 8 |
| 17 | -24.7556 | 0.15 | air |  |
| 18 | 73.8479 | 3.6 | 1.6968 / 55.52 | element 9 |
| 19 | -26.1689 | 0 | air |  |
| 20 | 18.5533 | 2.8 | 1.6968 / 55.52 | element 10 |
| 21 | 59.0346 | 8.9704 | air |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 1.3 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.344 | mm | 0.0374 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 25.941 | mm | 0.104 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.021 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
