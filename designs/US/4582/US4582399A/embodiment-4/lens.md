# Zoom lens, 12 elements, 76 to 146 mm, f/3.6

- lens: US4582399A/embodiment-4
- source: US4582399A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 76 to 146
- f_number: 3.6
- magnification: 0 and -1/50
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 76 to 146 mm at f/3.6. The table gives 4 positions.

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
| 1 | 76 | infinity | 3.6 | 2.217 | 22.285 | 8.172 | 53.32772 |
| 2 | 77.709 | 3754.4 | not given | 5.12 | 22.285 | 8.172 | 53.32774 |
| 3 | 146 | infinity | 3.6 | 27.662 | 0.601 | 4.412 | 53.32704 |
| 4 | 144.76 | 7508.2 | not given | 29.094 | 0.601 | 4.412 | 53.32706 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.8822 | 6.5 | 1.617 / 62.79 | element 1 |
| 2 | -112.4859 | 2.5 | 1.80518 / 25.43 | element 2 |
| 3 | -519.9799 | 0.2 | air |  |
| 4 | 119.6558 | 4 | 1.48749 / 70.15 | element 3 |
| 5 | -1448.6721 | d5 | air |  |
| 6 | -143.9423 | 4 | 1.80518 / 25.43 | element 4 |
| 7 | -41.9617 | 1.7 | 1.48749 / 70.15 | element 5 |
| 8 | 52.6514 | 4.4 | air |  |
| 9 | -40.4673 | 1.4 | 1.617 / 62.79 | element 6 |
| 10 | 134.6846 | d10 | air |  |
| 11 | 123.8962 | 6.5 | 1.50378 / 66.81 | element 7 |
| 12 | -25.5701 | 2 | 1.69895 / 30.12 | element 8 |
| 13 | -51.8687 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 23.9862 | 6.7 | 1.48749 / 70.15 | element 9 |
| 16 | 2509.3471 | 0.7 | air |  |
| 17 | 475.6668 | 2.1369 | 1.834 / 37.16 | element 10 |
| 18 | 84.9005 | 20.1619 | air |  |
| 19 | 73.949 | 3.2 | 1.8044 / 39.58 | element 11 |
| 20 | -502.5539 | 3.7 | air |  |
| 21 | -20.0936 | 2 | 1.7725 / 49.66 | element 12 |
| 22 | -37.3404 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76 | mm | 0.304 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 146 | mm | 0.584 | printed | Embodiment 4 in text.md |
| m_2 | magnification | position 2 | -0.02 |  | 0.05 | printed | Embodiment 4 and the text on focusing in text.md |
| m_4 | magnification | position 4 | -0.02 |  | 0.05 | printed | Embodiment 4 and the text on focusing in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a second value of d5 at each end for focusing to the magnification 1/50, with
  the first group moved to the front. The object distance of these positions is not printed; it is
  calculated so that the image stays in its place, and gives the magnification 1/50 within 4
  percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
