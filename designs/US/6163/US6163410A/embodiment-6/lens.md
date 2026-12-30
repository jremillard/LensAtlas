# Zoom lens with a gradient index element for an electronic camera, 3 elements, 4.22 to 11.59 mm, f/3.5 to 3.9

- lens: US6163410A/embodiment-6
- source: US6163410A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 4.22 to 11.59
- f_number: 3.5 to 3.9
- half_field_deg: 29.6 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for an electronic still camera. One of its elements has an index that falls
from the axis to the rim (gradient index), which gives a thick plate or meniscus the power of a
lens. 3 elements, all surfaces spherical. The plates at the end are filters and the cover glass of
the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² in the material, where r is the distance from the axis in mm.
  The index does not change along z.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 |
|---|---|---|---|---|---|
| 1 | 4.22 | 3.5 | 29.6 | 23.99294 | 1 |
| 2 | 7.46 | 3.7 | 16.3 | 7.93421 | 2.9358 |
| 3 | 11.59 | 3.9 | 10.5 | 0.5 | 5.39558 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.2538 | 0.9563 | 1.72916 / 54.68 | element 1 |
| 2 | 13.798 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 8.2784 | 6.1835 | gradient | element 2 |
| 5 | 3.7725 | 3.4709 | air |  |
| 6 | 9.3241 | 1.5 | 1.72916 / 54.68 | element 3 |
| 7 | -21.8979 | d7 | air |  |
| 8 | infinity | 1.8 | 1.61700 / 62.80 | filter or cover plate |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 11 | infinity | 1.2424 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.2600E-03 |
| 1 | 0.6563 | 1.64512 | -9.2557E-03 |
| 1 | 0.4861 | 1.66138 | -9.2700E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.22 | mm | 0.0169 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 7.46 | mm | 0.0298 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 11.59 | mm | 0.0464 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | back focal distance | position 1 | 1.2424 | mm | 0.004 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the table prints the focal lengths 4.22, 7.46, 11.59 mm, the table of spaces 4.22,
  7.46, 11.5 mm. The calculated ones are 4.220, 7.464, 11.587 mm, so the head is right.
- Traced with the gradient (the rod cut into 24 slices): focal length 4.220, 7.464, 11.587 mm, image
  1.2423, 1.2423, 1.2427 mm behind the last surface. The table prints 1.2424 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
