# Zoom lens, 10 elements, 24.5 to 47 mm, f/3.65

- lens: US4159165A/table-vi
- source: US4159165A
- example: Table VI in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.5 to 47
- f_number: 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 24.5 to 47 mm at f/3.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d10 | d19 |
|---|---|---|---|---|
| 1 | 24.5 | 3.65 | 28.258 | 40.1641 |
| 2 | 47 | 3.65 | 1 | 59.37163 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.156 | 7.293 | 1.517 / 64.2 | element 1 |
| 2 | 320.266 | 0.1 | air |  |
| 3 | 83.131 | 3.444 | 1.804 / 46.5 | element 2 |
| 4 | 25.469 | 5.142 | air |  |
| 5 | 75.186 | 2 | 1.804 / 46.5 | element 3 |
| 6 | 28.026 | 2.864 | air |  |
| 7 | 63.621 | 2.5 | 1.643 / 48 | element 4 |
| 8 | 26.621 | 4.844 | air |  |
| 9 | 30.017 | 4 | 1.805 / 25.5 | element 5 |
| 10 | 75.243 | d10 | air |  |
| 11 | 55.23 | 14.15 | 1.603 / 38 | element 6 |
| 12 | -18.062 | 2.1 | 1.805 / 25.5 | element 7 |
| 13 | -38.684 | 2 | air |  |
| 14 | 18.81 | 3.5 | 1.596 / 39.2 | element 8 |
| 15 | 116.243 | 1.062 | air |  |
| 16 | -102.385 | 5.319 | 1.785 / 25.7 | element 9 |
| 17 | 20.23 | 2.213 | air |  |
| 18 | -232.898 | 2.193 | 1.786 / 43.9 | element 10 |
| 19 | -26.201 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | Table VI in text.md |
| f_2 | focal length | position 2 | 47 | mm | 0.188 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text names an image frame of 24 x 36 mm, half its diagonal is 21.6 mm.
- The text gives back focal lengths of 40.1 and 59.1 mm; the table gives 40.16 and 59.37 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
