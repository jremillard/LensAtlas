# Zoom lens, 11 elements, -20.409 to 9.3148 mm

- lens: US5276760A/embodiment-8
- source: US5276760A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -20.409 to 9.3148
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 11 elements with spherical surfaces only. The focal
length is -20.409 to 9.3148 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 2.68.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d12 | d15 | d18 | d29 |
|---|---|---|---|---|---|---|
| 1 | -8.9312 | 0.3688 | 3.968 | 2.19 | 17.456 | 0.8923613 |
| 2 | -20.409 | 0.3688 | 0.714 | 10.848 | 12.052 | 0.8910202 |
| 3 | 9.3148 | 0.3688 | 4.05 | 16.246 | 3.318 | 0.8860197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6146 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 1.524 | air |  |
| 3 | -74.6155 | 1.2293 | 1.51823 / 58.96 | element 1 |
| 4 | -4.0566 | 0.3811 | air |  |
| 5 | 7.0093 | 1.3522 | 1.6223 / 53.2 | element 2 |
| 6 | -7.0093 | 0.6761 | air |  |
| 7 | -8.8766 | 1.0941 | 1.74 / 28.29 | element 3 |
| 8 | 2.9552 | 2.2373 | 1.53256 / 45.91 | element 4 |
| 9 | -11.8071 | 2.9134 | air |  |
| 10 | -23.0488 | 1.8193 | 1.53256 / 45.91 | element 5 |
| 11 | -6.8864 | 0.6023 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 19.9781 | 4.7819 | 1.51633 / 64.15 | element 6 |
| 14 | -19.9781 | 2.4585 | 1.5927 / 35.29 | element 7 |
| 15 | infinity | d15 | air |  |
| 16 | -66.817 | 1.2293 | 1.6968 / 55.52 | element 8 |
| 17 | 5.0867 | 1.8439 | 1.834 / 37.16 | element 9 |
| 18 | 9.5182 | d18 | air |  |
| 19 | 47.2753 | 3.0732 | 1.6968 / 55.52 | element 10 |
| 20 | -7.0683 | 1.2293 | 1.834 / 37.16 | element 11 |
| 21 | -15.1938 | 6.8839 | air |  |
| 22 | infinity | 21.5121 | 1.54869 / 45.55 | plane plate |
| 23 | infinity | 0.7376 | air |  |
| 24 | infinity | 1.9668 | 1.514 / 73 | plane plate |
| 25 | infinity | 0.0615 | air |  |
| 26 | infinity | 1.2293 | 1.52287 / 59.89 | plane plate |
| 27 | infinity | 13.1827 | air |  |
| 28 | infinity | 0.4917 | 1.51633 / 64.15 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | -20.409 | mm | 0.0816 | printed | Embodiment 8 in text.md |
| f_III | focal length of the third lens unit, surfaces 16 to 18 |  | -14.2734 | mm | 0.02 | printed | text behind the table of Embodiment 8 |
| f_IV | focal length of the surfaces behind space 18 |  | 20.23261 | mm | 0.02 | printed | text behind the table of Embodiment 8 |
| m_1 | magnification | position 1 | -4.172 |  | 0.021 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_2 | magnification | position 2 | -6.726 |  | 0.034 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_3 | magnification | position 3 | -10.81 |  | 0.054 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Optics between a fiber bundle and a camera. The patent scales everything so that the distance from
  the object to the image is 100. The table gives this distance at all three positions within 0.05.
- The focal lengths of the first and third position are printed as -7.2657 and 7.57723; the table
  gives -8.931 and 9.315. The second one, the magnifications of the lens units at all positions, the
  focal lengths of units III and IV and the constant distance of 100 follow from the table. So the
  table is taken as right, and these two values are not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
