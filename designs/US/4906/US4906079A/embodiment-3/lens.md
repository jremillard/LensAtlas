# Zoom lens, 9 elements, 8.2641 to 23.213 mm, f/2.8

- lens: US4906079A/embodiment-3
- source: US4906079A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2641 to 23.213
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 8.2641 to 23.213 mm at f/2.8. The table gives 3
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
| 1 | 8.2641 | 2.8 | 0.6 | 1.049 | 13.466 | 1.197565 |
| 2 | 13.795 | 2.8 | 7.614 | 1.814 | 5.687 | 1.197688 |
| 3 | 23.213 | 2.8 | 13.283 | 1 | 0.832 | 1.197872 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7617 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 17.1917 | 0.5 | air |  |
| 3 | 17.9233 | 8 | 1.7725 / 49.66 | element 2 |
| 4 | 292.8233 | d4 | air |  |
| 5 | 50.4082 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.4202 | 3.4 | air |  |
| 7 | -16.725 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 35.7904 | d8 | air |  |
| 9 | 21.857 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -326.2179 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 9.3737 | 2.5 | 1.7495 / 35.27 | element 6 |
| 13 | -14.4963 | 1.1838 | air |  |
| 14 | -7.3176 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 10.8802 | 1.8442 | air |  |
| 16 | -14.1044 | 2.3 | 1.60311 / 60.7 | element 8 |
| 17 | -7.2266 | 0.15 | air |  |
| 18 | 23.7943 | 3.8 | 1.60311 / 60.7 | element 9 |
| 19 | -12.2012 | 2 | air |  |
| 20 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 21 | infinity | 1 | 1.51633 / 64.15 |  |
| 22 | infinity | 4 | 1.54771 / 62.83 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 23.213 | mm | 0.0929 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0035 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
