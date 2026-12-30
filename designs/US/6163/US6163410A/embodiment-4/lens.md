# Zoom lens with a gradient index element for an electronic camera, 5 elements, 6.12 to 17.41 mm, f/3.1 to 3.4

- lens: US6163410A/embodiment-4
- source: US6163410A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 17.41
- f_number: 3.1 to 3.4
- half_field_deg: 32 to 11.4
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

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.12 | 3.1 | 32 | 1.89674 | 15.19674 | 2.27608 | 0.92932 | 0.19982 |
| 2 | 10.37 | 3.3 | 18.9 | 6.02579 | 7.32933 | 0.14807 | 3.69229 | 3.32183 |
| 3 | 17.41 | 3.4 | 11.4 | 9.83419 | 1 | 0.42202 | 5.15328 | 4.12121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5966 | 2.4811 | 1.84666 / 23.78 | element 1 |
| 2 | 83.9279 | d2 | air |  |
| 3 | 2148.0415 | 0.7999 | 1.77250 / 49.60 | element 2 |
| 4 | 7.7737 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | infinity | 7.0573 | gradient | element 3 |
| 7 | infinity | d7 | air |  |
| 8 | 25.3819 | 0.7999 | 1.84666 / 23.78 | element 4 |
| 9 | 6.9348 | d9 | air |  |
| 10 | 160.7405 | 2.002 | 1.84666 / 23.78 | element 5 |
| 11 | -9.8318 | d11 | air |  |
| 12 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 13 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 16 | infinity | 1.1568 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.2600E-03 | 1.0785E-05 |
| 1 | 0.6563 | 1.64512 | -9.2557E-03 | 1.0780E-05 |
| 1 | 0.4861 | 1.66138 | -9.2700E-03 | 1.0796E-05 |
| 1 | 0.4358 | 1.67083 | -9.2518E-03 | 1.1185E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10.37 | mm | 0.0415 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 17.41 | mm | 0.0696 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | back focal distance | position 1 | 1.1568 | mm | 0.004 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 6.120, 10.369, 17.415 mm,
  image 1.1577, 1.1616, 1.1661 mm behind the last surface. The table prints 1.1568 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
