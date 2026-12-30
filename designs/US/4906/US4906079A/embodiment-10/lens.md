# Zoom lens, 11 elements, 9.28 to 26.176 mm, f/1.4

- lens: US4906079A/embodiment-10
- source: US4906079A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 26.176
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.28 to 26.176 mm at f/1.4. The table gives 3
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
| 1 | 9.28 | 1.4 | 0.6 | 0.689 | 16.603 | 0.2502816 |
| 2 | 15.558 | 1.4 | 9.413 | 1.468 | 7.012 | 0.2501723 |
| 3 | 26.176 | 1.4 | 16.561 | 0.5 | 0.832 | 0.2500409 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.5275 | 1.7 | 1.84666 / 23.78 | element 1 |
| 2 | 20.1365 | 0.45 | air |  |
| 3 | 21.6926 | 6.1 | 1.6968 / 55.52 | element 2 |
| 4 | 1445.5992 | d4 | air |  |
| 5 | 65.3019 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 10.5838 | 3.7 | air |  |
| 7 | -20.8855 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 37.8092 | d8 | air |  |
| 9 | 25.2048 | 2.3 | 1.84666 / 23.78 | element 5 |
| 10 | -194.5321 | d10 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | 46.3725 | 6 | 1.60311 / 60.7 | element 6 |
| 13 | -18.4307 | 1.6 | air |  |
| 14 | -10.702 | 1.2 | 1.84666 / 23.78 | element 7 |
| 15 | -21.1903 | 5.639 | air |  |
| 16 | -78.4887 | 3.7 | 1.6968 / 55.52 | element 8 |
| 17 | -19.0712 | 0.15 | air |  |
| 18 | 61.8691 | 4.3 | 1.6968 / 55.52 | element 9 |
| 19 | -28.7655 | 0.15 | air |  |
| 20 | 43.1682 | 2.7 | 1.6968 / 55.52 | element 10 |
| 21 | -90.4107 | 1.4 | air |  |
| 22 | -22.702 | 1.2 | 1.84666 / 23.78 | element 11 |
| 23 | -103.0298 | 1 | air |  |
| 24 | infinity | 8.9 | 1.51633 / 64.15 |  |
| 25 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 26 | infinity | 1.5 | air |  |
| 27 | infinity | 1.3 | 1.51633 / 64.15 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.28 | mm | 0.0371 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 26.176 | mm | 0.105 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.008 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
