# Printing zoom lens, 7 elements, 144.54 to 170.11 mm

- lens: US5353161A/embodiment-2
- source: US5353161A
- example: Second embodiment in text.md
- type: zoom lens for photo printing
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 144.54 to 170.11
- f_number: 8.9 to 8
- magnification: -1/1.38 to -1/2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for photo printing by Fuji Photo Optical Co., Ltd. from the patent "Variable focal
length lens". It has 7 elements with spherical surfaces only. The focal length is 144.54 to 170.11
mm at f/8.9 to 8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 48.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d4 | d13 |
|---|---|---|---|---|---|
| 1 | 170.11 | 397.7 | 8.9 | 7.819 | 219.6183 |
| 2 | 155.12 | 436.62 | 8.3 | 20.87 | 167.8055 |
| 3 | 144.54 | 447.49 | 8 | 31.704 | 146.1638 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.848 | 4.5 | 1.60342 / 38 | element 1 |
| 2 | 111.271 | 2.1 | air |  |
| 3 | -139.911 | 2 | 1.51823 / 59 | element 2 |
| 4 | 97.205 | d4 | air |  |
| 5 | 60.049 | 5 | 1.744 / 44.9 | element 3 |
| 6 | -479.256 | 16.12 | air |  |
| 7 | 42.664 | 6 | 1.618 / 63.4 | element 4 |
| 8 | -61.681 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.749 | 28.17 | air |  |
| 10 | -26.593 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -57.313 | 1 | air |  |
| 12 | -106.1 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -41.97 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 170.11 | mm | 0.68 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 155.12 | mm | 0.62 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 144.54 | mm | 0.578 | printed | Second embodiment in text.md |
| im_1 | image distance behind the last surface | position 1 | 219.56 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |
| im_2 | image distance behind the last surface | position 2 | 167.73 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |
| im_3 | image distance behind the last surface | position 3 | 146.08 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications but not the object distances. They are calculated here from
  the table; print and negative are then 700 mm apart at every position.
- The surfaces are numbered from the side of the print.
- The printed image height of the first position is 39.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
