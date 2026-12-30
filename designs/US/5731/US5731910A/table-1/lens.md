# Camera zoom adapter, 4 elements

- lens: US5731910A/table-1
- source: US5731910A
- example: Table 1
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 9
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A camera zoom adapter by Carl Zeiss Jena GmbH from the patent "Optical system with variable image
scale". It has 4 elements with spherical surfaces only. Object and image are both at finite
distances. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the e line too.
- The surfaces are in the order of the patent.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 0.935 mm for
  drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | zoom factor | object distance | d6 | S2 |
|---|---|---|---|---|
| 1 | 1 | 54.326 | 54.717 | 44.957 |
| 2 | 1.5 | 24.792 | 60.949 | 68.219 |
| 3 | 2 | 18.698 | 52.126 | 83.136 |
| 4 | 2.5 | 19.428 | 41.766 | 92.766 |
| 5 | 3 | 21.257 | 32.256 | 100.447 |
| 6 | 3.5 | 23.149 | 23.676 | 107.135 |
| 7 | 4 | 24.894 | 15.875 | 113.191 |
| 8 | 4.5 | 26.459 | 8.708 | 118.793 |
| 9 | 5 | 27.856 | 2.06 | 124.044 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.09 | 5.1 | 1.60994 / 56.38 | element 1 |
| 2 | -16.555 | 2.9 | 1.67764 / 31.97 | element 2 |
| 3 | -41.726 | d6 | air |  |
| 4 | 41.129 | 4.97 | 1.60994 / 56.38 | element 3 |
| 5 | -16.555 | 3.03 | 1.67764 / 31.97 | element 4 |
| 6 | -53.884 | S2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface of the table to the paraxial image | position 1 | 44.957 | mm | 0.18 | printed | last distance of the table |
| image_2 | distance from the last surface of the table to the paraxial image | position 2 | 68.219 | mm | 0.273 | printed | last distance of the table |
| image_3 | distance from the last surface of the table to the paraxial image | position 3 | 83.136 | mm | 0.333 | printed | last distance of the table |
| image_4 | distance from the last surface of the table to the paraxial image | position 4 | 92.766 | mm | 0.371 | printed | last distance of the table |
| image_5 | distance from the last surface of the table to the paraxial image | position 5 | 100.447 | mm | 0.402 | printed | last distance of the table |
| image_6 | distance from the last surface of the table to the paraxial image | position 6 | 107.135 | mm | 0.429 | printed | last distance of the table |
| image_7 | distance from the last surface of the table to the paraxial image | position 7 | 113.191 | mm | 0.453 | printed | last distance of the table |
| image_8 | distance from the last surface of the table to the paraxial image | position 8 | 118.793 | mm | 0.475 | printed | last distance of the table |
| image_9 | distance from the last surface of the table to the paraxial image | position 9 | 124.044 | mm | 0.496 | printed | last distance of the table |

## Printed but not compared

- The zoom factors 1 to 5 are relative. The table gives magnifications of 0.732 times these numbers.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance d6 at zoom factor 3 is printed as 21.256. The values next to it are 41.766 and
  23.676, and with 32.256 the image is at the printed distance, as at all other positions. So 32.256
  is used here.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Index: the patent does not say for which light it is. Both glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.60994 is the glass with 1.60738 at the
  d line.
