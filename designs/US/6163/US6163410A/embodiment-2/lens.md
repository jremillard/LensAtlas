# Zoom lens with a gradient index element for an electronic camera, 5 elements, 6.68 to 19.39 mm, f/2.4 to 4.2

- lens: US6163410A/embodiment-2
- source: US6163410A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 19.39
- f_number: 2.4 to 4.2
- half_field_deg: 30 to 9.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for an electronic still camera. One of its elements has an index that falls
from the axis to the rim (gradient index), which gives a thick plate or meniscus the power of a
lens. 5 elements, all surfaces spherical. The plates at the end are filters and the cover glass of
the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ in the material, where r is the distance from the axis
  in mm. The index does not change along z.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 6.68 | 2.4 | 30 | 14.87539 | 7.18816 | 0.95504 |
| 2 | 10.93 | 3.1 | 18 | 8.67516 | 8.2551 | 6.09207 |
| 3 | 19.39 | 4.2 | 9.9 | 2 | 15.35672 | 5.68683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -361.5471 | 1 | 1.81600 / 46.62 | element 1 |
| 2 | 7.0279 | 0.827 | air |  |
| 3 | 7.6415 | 2.4141 | 1.84666 / 23.78 | element 2 |
| 4 | 12.9691 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | infinity | 4.7683 | gradient | element 3 |
| 7 | infinity | d7 | air |  |
| 8 | 11.9747 | 0.9999 | 1.84666 / 23.78 | element 4 |
| 9 | 6.5959 | d9 | air |  |
| 10 | 21.3761 | 1.8432 | 1.88300 / 40.76 | element 5 |
| 11 | -21.3051 | 1 | air |  |
| 12 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 13 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 16 | infinity | 1.1681 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -9.4769E-03 | 4.7643E-06 |
| 1 | 0.6563 | 1.7425 | -9.4684E-03 | 4.7643E-06 |
| 1 | 0.4861 | 1.7675 | -9.4968E-03 | 4.7643E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.68 | mm | 0.0267 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.39 | mm | 0.0776 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | back focal distance | position 1 | 1.1681 | mm | 0.004 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 6.682, 10.927, 19.389 mm,
  image 1.1688, 1.1558, 1.1516 mm behind the last surface. The table prints 1.1681 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
