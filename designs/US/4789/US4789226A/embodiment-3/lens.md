# Zoom lens, 13 elements, 51.75 to 241.25 mm, f/5

- lens: US4789226A/embodiment-3
- source: US4789226A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.75 to 241.25
- f_number: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 51.75 to 241.25 mm at f/5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: behind surface 17, at the distance s17 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d17 | d23 | s17 |
|---|---|---|---|---|---|---|---|
| 1 | 51.75 | 5 | 2.733 | 35.896 | 13.443 | 39.68655 | 11.443 |
| 2 | 100 | 5 | 24.335 | 20.406 | 7.299 | 60.09424 | 5.299 |
| 3 | 241.25 | 5 | 50.233 | 0.535 | 5.002 | 81.04553 | 3.002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.361 | 2.8 | 1.84666 / 23.88 | element 1 |
| 2 | 67.753 | 7 | 1.48749 / 70.15 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 88.37 | 5.7 | 1.51742 / 52.41 | element 3 |
| 5 | -1294.543 | d5 | air |  |
| 6 | -178.326 | 1.5 | 1.7725 / 49.66 | element 4 |
| 7 | 36.631 | 5 | air |  |
| 8 | -53.997 | 1.51 | 1.7859 / 44.18 | element 5 |
| 9 | 78.31 | 1.84 | air |  |
| 10 | 66.355 | 5.4 | 1.7847 / 26.22 | element 6 |
| 11 | -51.596 | 1.6 | 1.7725 / 49.66 | element 7 |
| 12 | -202.724 | d12 | air |  |
| 13 | 146.837 | 3.8 | 1.67003 / 47.25 | element 8 |
| 14 | -80.269 | 0.1 | air |  |
| 15 | 34.08 | 7.6 | 1.48749 / 70.15 | element 9 |
| 16 | -60.335 | 1.7 | 1.71737 / 29.51 | element 10 |
| 17 | 70.612 | d17 | air |  |
| 18 | 37.699 | 5 | 1.48749 / 70.15 | element 11 |
| 19 | 107.922 | 28.76 | air |  |
| 20 | 72.285 | 5 | 1.53172 / 48.9 | element 12 |
| 21 | -63.118 | 3 | air |  |
| 22 | -26.315 | 1.5 | 1.7725 / 49.66 | element 13 |
| 23 | -112.16 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.75 | mm | 0.207 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 241.25 | mm | 0.965 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop 2.00 mm in front of surface 18 in all embodiments; s17 is d17 less 2.00.
- The image distance is not printed; it is calculated. With it the lens is 180.67 mm long at the
  short end; the printed overall length is 180.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
