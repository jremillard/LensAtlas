# Zoom lens, 15 elements, 25.5 to 125 mm, f/3.65

- lens: US4299454A/table-viii
- source: US4299454A
- example: TABLE VIII in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 125
- f_number: 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Wide angle to long focus zoom lens". It has 15
elements with spherical surfaces only. The focal length is 25.5 to 125 mm at f/3.65. The table gives
4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d13 | d17 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.65 | 0.5 | 29.37 | 4.79 | 16.63 | 0.54 | 39.43445 |
| 2 | 40.4 | 3.65 | 8.08 | 21.73 | 0.01 | 10.71 | 11.28 | 39.57639 |
| 3 | 85 | 3.65 | 26.28 | 3.8 | 6.22 | 2.08 | 13.44 | 39.5071 |
| 4 | 125 | 3.65 | 29.6 | 0.43 | 0.01 | 0.4 | 21.38 | 39.52411 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 445.579 | 3.5 | 1.847 / 23.8 | element 1 |
| 2 | 46.817 | 9.7 | 1.806 / 40.7 | element 2 |
| 3 | -323.931 | 0.15 | air |  |
| 4 | 44.318 | 6 | 1.827 / 39.5 | element 3 |
| 5 | 98.638 | d5 | air |  |
| 6 | 152.122 | 2 | 1.84 / 42.8 | element 4 |
| 7 | 16.665 | 8.4 | air |  |
| 8 | -66.642 | 2 | 1.84 / 42.8 | element 5 |
| 9 | 58.409 | 0.5 | air |  |
| 10 | 32.864 | 7.7 | 1.733 / 28.1 | element 6 |
| 11 | -30.877 | 2 | 1.7 / 55.3 | element 7 |
| 12 | 197.121 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 40.025 | 1.2 | 1.847 / 23.8 | element 8 |
| 15 | 24.132 | 1.3 | air |  |
| 16 | 28.626 | 3.3 | 1.806 / 40.7 | element 9 |
| 17 | -425.01 | d17 | air |  |
| 18 | 41.374 | 2 | 1.854 / 23.6 | element 10 |
| 19 | 28.237 | 4.5 | 1.732 / 52 | element 11 |
| 20 | -456.281 | 3.24 | air |  |
| 21 | -209.078 | 2.49 | 1.785 / 48.8 | element 12 |
| 22 | 20.252 | 6.1 | 1.475 / 70.3 | element 13 |
| 23 | -38.872 | d23 | air |  |
| 24 | -1513.366 | 6.1 | 1.488 / 70.4 | element 14 |
| 25 | -26.32 | 2.5 | air |  |
| 26 | -24.591 | 2.5 | 1.832 / 30.6 | element 15 |
| 27 | -56.837 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.43 | printed | TABLE VIII in text.md |
| f_2 | focal length | position 2 | 40.4 | mm | 0.69 | printed | TABLE VIII in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.45 | printed | TABLE VIII in text.md |
| f_4 | focal length | position 4 | 125 | mm | 2.12 | printed | TABLE VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns Z4 and Z5 of the table of spaces are exchanged here. As printed, the image would move
  by 34 mm; exchanged, it stays within 0.15 mm, and the focal lengths fit within 1.1 %.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
