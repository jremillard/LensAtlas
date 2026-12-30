# Zoom lens with a gradient index element for an electronic camera, 6 elements, 6.58 to 18.18 mm, f/3.8 to 4.8

- lens: US6163410A/embodiment-3
- source: US6163410A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 6.58 to 18.18
- f_number: 3.8 to 4.8
- half_field_deg: 29.9 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for an electronic still camera. One of its elements has an index that falls
from the axis to the rim (gradient index), which gives a thick plate or meniscus the power of a
lens. 6 elements, all surfaces spherical. The plates at the end are filters and the cover glass of
the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² in the material, where r is the distance from the axis in mm.
  The index does not change along z.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.58 | 3.8 | 29.9 | 1.06245 | 10.7236 | 0.49996 |
| 2 | 10.05 | 4 | 18.1 | 2.8546 | 6.43554 | 2.33703 |
| 3 | 18.18 | 4.8 | 10 | 3.49323 | 0.5 | 8.32438 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.8604 | 2.1134 | 1.83481 / 42.72 | element 1 |
| 2 | -391.7314 | d2 | air |  |
| 3 | 103.5216 | 1 | 1.61800 / 63.33 | element 2 |
| 4 | 6.9508 | 1.4921 | air |  |
| 5 | -7.4105 | 1 | 1.72916 / 54.68 | element 3 |
| 6 | -68.1757 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 87.3294 | 5.8926 | gradient | element 4 |
| 9 | infinity | 4.0561 | air |  |
| 10 | 12.5839 | 1 | 1.84666 / 23.78 | element 5 |
| 11 | 8.5354 | 5.1373 | air |  |
| 12 | 13.2633 | 1.2214 | 1.83481 / 42.72 | element 6 |
| 13 | 136.3787 | d13 | air |  |
| 14 | infinity | 1.8 | 1.61700 / 62.80 | filter or cover plate |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 17 | infinity | 1.1715 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.2600E-03 |
| 1 | 0.6563 | 1.64512 | -9.2557E-03 |
| 1 | 0.4861 | 1.66138 | -9.2700E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.58 | mm | 0.0263 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.18 | mm | 0.0727 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | back focal distance | position 1 | 1.1715 | mm | 0.004 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 6.586, 10.048, 18.185 mm,
  image 1.1726, 1.1681, 1.1490 mm behind the last surface. The table prints 1.1715 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
