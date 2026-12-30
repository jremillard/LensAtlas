# Printing zoom lens, 7 elements, 144.29 to 169.66 mm

- lens: US5353161A/embodiment-3
- source: US5353161A
- example: Third embodiment in text.md
- type: zoom lens for photo printing
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 144.29 to 169.66
- f_number: 8.9 to 8
- magnification: -1/1.38 to -1/2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for photo printing by Fuji Photo Optical Co., Ltd. from the patent "Variable focal
length lens". It has 7 elements with spherical surfaces only. The focal length is 144.29 to 169.66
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
| 1 | 169.66 | 400.32 | 8.9 | 8.513 | 217.0873 |
| 2 | 154.8 | 437.66 | 8.3 | 22.42 | 165.6876 |
| 3 | 144.29 | 447.97 | 8 | 33.844 | 144.3741 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.422 | 4.5 | 1.62004 / 36.3 | element 1 |
| 2 | 112.367 | 2.1 | air |  |
| 3 | -149.846 | 2 | 1.51742 / 52.2 | element 2 |
| 4 | 91.878 | d4 | air |  |
| 5 | 57.138 | 5 | 1.7352 / 41 | element 3 |
| 6 | -465.376 | 11.88 | air |  |
| 7 | 43.294 | 6 | 1.62299 / 58.1 | element 4 |
| 8 | -56.918 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.294 | 31.71 | air |  |
| 10 | -27.792 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -55.843 | 1 | air |  |
| 12 | -97.712 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -44.518 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169.66 | mm | 0.679 | printed | Third embodiment in text.md |
| f_2 | focal length | position 2 | 154.8 | mm | 0.619 | printed | Third embodiment in text.md |
| f_3 | focal length | position 3 | 144.29 | mm | 0.577 | printed | Third embodiment in text.md |
| im_1 | image distance behind the last surface | position 1 | 217 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |
| im_2 | image distance behind the last surface | position 2 | 165.64 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |
| im_3 | image distance behind the last surface | position 3 | 144.25 | mm | 0.6 | printed | "Finite back focal length Bf" in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications but not the object distances. They are calculated here from
  the table; print and negative are then 700 mm apart at every position.
- The surfaces are numbered from the side of the print.
- D at 1/2.00 is printed as 22.842. Used here: 22.42. Only with this value the focal length
  (154.80), the image distance (165.64) and the constant 700 mm follow.
- The printed image height of the first position is 39.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
