# Camera lens, 8 elements, 3.47 mm, f/2.8

- lens: US6493157B1/embodiment-1
- source: US6493157B1
- example: Table 1, Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-capturing lens". It has 8
elements with spherical surfaces only. The focal length is 3.47 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8776 | 3.82 | 1.803965 / 46.6 | element 1 |
| 2 | 55.5712 | 0.2 | air |  |
| 3 | 10.6699 | 1.2 | 1.83477 / 42.7 | element 2 |
| 4 | 5.4204 | 2.61 | air |  |
| 5 | -81.5625 | 1.2 | 1.83477 / 42.7 | element 3 |
| 6 | 6.6715 | 3.6 | air |  |
| 7 | -27.8214 | 4.77 | 1.846587 / 23.8 | element 4 |
| 8 | -10.4965 | 4.79 | air |  |
| 9 | infinity | 0.28 | air | stop |
| 10 | 5.5157 | 3.28 | 1.574982 / 41.5 | element 5 |
| 11 | -5.5157 | 1.26 | 1.846587 / 23.8 | element 6 |
| 12 | 6.8498 | 0.43 | air |  |
| 13 | 51.5053 | 3.08 | 1.754971 / 52.3 | element 7 |
| 14 | -7.4585 | 0.2 | air |  |
| 15 | 9.9991 | 2.93 | 1.772469 / 49.6 | element 8 |
| 16 | -65.9881 | 2 | air |  |
| 17 | infinity | 2.45 | 1.516314 / 64.1 | plane plate |
| 18 | infinity | 1.89 | air |  |
| 19 | infinity | -0.05283688 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.021 | printed | Table 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a focal length of 3.47; the table gives 3.451. The printed length of the lens
  (33.66), its distance to the image (5.45, counted in air) and the sharpness over the picture agree
  with the table.
- The image lies near the last plane surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
