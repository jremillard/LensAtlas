# Zoom lens, 12 elements, 76.049 to 145.973 mm, f/3.6

- lens: US4582399A/embodiment-5
- source: US4582399A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 76.049 to 145.973
- f_number: 3.6
- magnification: 0 and -1/50
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 76.049 to 145.973 mm at f/3.6. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 76.049 | infinity | 3.6 | 2.521 | 22.465 | 8.451 | 51.91861 |
| 2 | 77.79 | 3755.1 | not given | 5.545 | 22.465 | 8.451 | 51.91863 |
| 3 | 145.973 | infinity | 3.6 | 28.646 | 0.763 | 4.027 | 51.92038 |
| 4 | 144.82 | 7500.9 | not given | 30.139 | 0.763 | 4.027 | 51.92037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.94 | 6.5 | 1.62041 / 60.27 | element 1 |
| 2 | -111.2308 | 2.5 | 1.80518 / 25.43 | element 2 |
| 3 | -599.8178 | 0.2 | air |  |
| 4 | 127.8805 | 4 | 1.48749 / 70.15 | element 3 |
| 5 | -1049.4154 | d5 | air |  |
| 6 | -141.5722 | 4 | 1.84666 / 23.88 | element 4 |
| 7 | -42.568 | 1.7 | 1.51633 / 64.15 | element 5 |
| 8 | 57.7618 | 4.4 | air |  |
| 9 | -42.1712 | 1.4 | 1.6228 / 57.06 | element 6 |
| 10 | 128.1566 | d10 | air |  |
| 11 | 145.1361 | 6.5 | 1.60729 / 49.19 | element 7 |
| 12 | -26.7115 | 2 | 1.7847 / 26.22 | element 8 |
| 13 | -61.1277 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 23.9982 | 6.7 | 1.48749 / 70.15 | element 9 |
| 16 | 832.5575 | 0.7 | air |  |
| 17 | 568.476 | 2.1369 | 1.834 / 37.16 | element 10 |
| 18 | 80.9286 | 19.371 | air |  |
| 19 | 70.496 | 3.2 | 1.8044 / 39.58 | element 11 |
| 20 | -624.5135 | 5.18 | air |  |
| 21 | -20.0501 | 2 | 1.7725 / 49.66 | element 12 |
| 22 | -36.8514 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.049 | mm | 0.304 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 145.973 | mm | 0.584 | printed | Embodiment 5 in text.md |
| m_2 | magnification | position 2 | -0.02 |  | 0.05 | printed | Embodiment 5 and the text on focusing in text.md |
| m_4 | magnification | position 4 | -0.02 |  | 0.05 | printed | Embodiment 5 and the text on focusing in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a second value of d5 at each end for focusing to the magnification 1/50, with
  the first group moved to the front. The object distance of these positions is not printed; it is
  calculated so that the image stays in its place, and gives the magnification 1/50 within 4
  percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
