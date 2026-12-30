# Zoom lens with a gradient index element for an electronic camera, 6 elements, 4.89 to 20.4 mm, f/3.2 to 6.6

- lens: US6163410A/embodiment-11
- source: US6163410A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 4.89 to 20.4
- f_number: 3.2 to 6.6
- half_field_deg: 38.3 to 9.6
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
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ in the material, where r is the distance from the axis
  in mm. The index does not change along z.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.89 | 3.2 | 38.3 | 17.65743 | 4.75469 | 2 |
| 2 | 8.63 | 4.1 | 22.2 | 8.86991 | 6.19762 | 5.65005 |
| 3 | 20.4 | 6.6 | 9.6 | 1 | 16.16667 | 9.32004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8104 | 2.6456 | 1.74100 / 52.64 | element 1 |
| 2 | 6.7693 | 2.5884 | air |  |
| 3 | 330.8548 | 0.8 | 1.60300 / 65.44 | element 2 |
| 4 | 8.6751 | 0.7126 | air |  |
| 5 | 8.4625 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 16.3699 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | infinity | 5.4448 | gradient | element 4 |
| 9 | -40.2775 | d9 | air |  |
| 10 | 7.186 | 2.8854 | 1.78472 / 25.68 | element 5 |
| 11 | 4.5503 | d11 | air |  |
| 12 | 29.4393 | 2 | 1.69680 / 55.53 | element 6 |
| 13 | -12.3722 | 0.2 | air |  |
| 14 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 15 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | 1.1493 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -6.2418E-03 | -1.1880E-05 |
| 1 | 0.6563 | 1.69475 | -6.2588E-03 | -1.1912E-05 |
| 1 | 0.4861 | 1.71225 | -6.2021E-03 | -1.1804E-05 |
| 1 | 0.4358 | 1.72241 | -6.1441E-03 | -1.1589E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.89 | mm | 0.0196 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 8.63 | mm | 0.0345 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 20.4 | mm | 0.0816 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | back focal distance | position 1 | 1.1493 | mm | 0.004 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 4.891, 8.627, 20.399 mm, image
  1.1497, 1.1369, 1.0727 mm behind the last surface. The table prints 1.1493 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
