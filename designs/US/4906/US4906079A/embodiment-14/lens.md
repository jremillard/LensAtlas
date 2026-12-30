# Zoom lens, 11 elements, 9.3127 to 26.144 mm, f/1.4

- lens: US4906079A/embodiment-14
- source: US4906079A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3127 to 26.144
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.3127 to 26.144 mm at f/1.4. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d10 | d27 |
|---|---|---|---|---|---|---|
| 1 | 9.3127 | 1.4 | 0.6 | 0.697 | 16.541 | 0.2429157 |
| 2 | 15.5 | 1.4 | 9.3 | 1.279 | 7.259 | 0.2426232 |
| 3 | 26.144 | 1.4 | 16.507 | 0.5 | 0.832 | 0.2424784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.2862 | 1.75 | 1.84666 / 23.78 | element 1 |
| 2 | 19.3341 | 0.7 | air |  |
| 3 | 21.2814 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 243.9029 | d4 | air |  |
| 5 | 42.3398 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.9825 | 4.2 | air |  |
| 7 | -21.9765 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 32.2503 | d8 | air |  |
| 9 | 21.3499 | 2.6 | 1.84666 / 23.78 | element 5 |
| 10 | -194.8388 | d10 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 31.9542 | 2.8 | 1.7725 / 49.66 | element 6 |
| 13 | -33.1146 | 0.75 | air |  |
| 14 | -15.9754 | 1.2 | 1.84666 / 23.78 | element 7 |
| 15 | -44.5166 | 4.2974 | air |  |
| 16 | -75.925 | 1.2 | 1.84666 / 23.78 | element 8 |
| 17 | 32.822 | 1.1 | air |  |
| 18 | 929.0165 | 2.7 | 1.6968 / 55.52 | element 9 |
| 19 | -25.4942 | 0.15 | air |  |
| 20 | 39.6975 | 4.5 | 1.6968 / 55.52 | element 10 |
| 21 | -26.4889 | 0 | air |  |
| 22 | 25.8811 | 2.5 | 1.6968 / 55.52 | element 11 |
| 23 | 83.5812 | 11 | air |  |
| 24 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 1.3 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.144 | mm | 0.105 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
