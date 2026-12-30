# Zoom lens, 10 elements, 24.5 to 47 mm, f/3.8

- lens: US4159165A/table-iii
- source: US4159165A
- example: Table III in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.5 to 47
- f_number: 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 24.5 to 47 mm at f/3.8. The table gives 2 positions.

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

| position | focal length | F-number | d8 | d19 |
|---|---|---|---|---|
| 1 | 24.5 | 3.8 | 26.678 | 40.27896 |
| 2 | 47 | 3.8 | 0.5 | 60.33037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.914 | 4.311 | 1.723 / 38 | element 1 |
| 2 | -4499.984 | 0.2 | air |  |
| 3 | 81.344 | 3.494 | 1.743 / 49.2 | element 2 |
| 4 | 19.449 | 9.955 | air |  |
| 5 | 243.411 | 2.5 | 1.62 / 60.3 | element 3 |
| 6 | 28.774 | 4.278 | air |  |
| 7 | 28.163 | 4 | 1.757 / 31.8 | element 4 |
| 8 | 59.412 | d8 | air |  |
| 9 | 70.251 | 4 | 1.582 / 42 | element 5 |
| 10 | 405.396 | 1 | air |  |
| 11 | 48.48 | 2.5 | 1.757 / 26.9 | element 6 |
| 12 | 15.07 | 3.4 | 1.584 / 41.6 | element 7 |
| 13 | -385.591 | 1.7 | air |  |
| 14 | 19.361 | 3.5 | 1.593 / 35.5 | element 8 |
| 15 | 194.059 | 1.814 | air |  |
| 16 | 872.546 | 6.633 | 1.785 / 26.1 | element 9 |
| 17 | 19.239 | 2.922 | air |  |
| 18 | 132.125 | 2.193 | 1.804 / 46.5 | element 10 |
| 19 | -36.867 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.196 | printed | Table III in text.md |
| f_2 | focal length | position 2 | 47 | mm | 0.377 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text names an image frame of 24 x 36 mm, half its diagonal is 21.6 mm.
- The printed focal lengths are round numbers; the table gives 24.65 and 47.31.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.033 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
