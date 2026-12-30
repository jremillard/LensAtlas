# Zoom lens, 10 elements, 9.321 to 26.105 mm, f/1.4

- lens: US4906079A/embodiment-15
- source: US4906079A
- example: Embodiment 15 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.321 to 26.105
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9.321 to 26.105 mm at f/1.4. The table gives 3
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
| 1 | 9.321 | 1.4 | 0.6 | 0.679 | 17.02 | 0.2343492 |
| 2 | 15.49 | 1.4 | 9.523 | 1.271 | 7.505 | 0.2341633 |
| 3 | 26.105 | 1.4 | 16.967 | 0.5 | 0.832 | 0.2339955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.459 | 1.7 | 1.84666 / 23.78 | element 1 |
| 2 | 18.9005 | 0.8 | air |  |
| 3 | 20.8238 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 260.4979 | d4 | air |  |
| 5 | 53.1445 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.5206 | 3.8 | air |  |
| 7 | -29.2964 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 33.885 | d8 | air |  |
| 9 | 18.0053 | 2.3 | 1.84666 / 23.78 | element 5 |
| 10 | 238.1386 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 127.2469 | 6.8044 | 1.834 / 37.16 | element 6 |
| 13 | -39.6419 | 0.15 | air |  |
| 14 | 30.0401 | 2.4 | 1.6968 / 55.52 | element 7 |
| 15 | -146.7701 | 1 | air |  |
| 16 | -21.5018 | 3 | 1.84666 / 23.78 | element 8 |
| 17 | 23.6009 | 1.9688 | air |  |
| 18 | -147.0434 | 3.5 | 1.6968 / 55.52 | element 9 |
| 19 | -17.6852 | 0.15 | air |  |
| 20 | 23.0333 | 5.3 | 1.6968 / 55.52 | element 10 |
| 21 | -31.5816 | 1 | air |  |
| 22 | infinity | 12 | 1.51633 / 64.15 |  |
| 23 | infinity | 0.3 | air |  |
| 24 | infinity | 6 | 1.54771 / 62.83 |  |
| 25 | infinity | 2.5 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.321 | mm | 0.0373 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 26.105 | mm | 0.104 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.029 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
