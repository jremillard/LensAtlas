# Zoom lens with a gradient index element for an electronic camera, 4 elements, 7.82 to 23.55 mm, f/2.6 to 5

- lens: US6163410A/embodiment-7
- source: US6163410A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7.82 to 23.55
- f_number: 2.6 to 5
- half_field_deg: 22.9 to 7.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for an electronic still camera. One of its elements has an index that falls
from the axis to the rim (gradient index), which gives a thick plate or meniscus the power of a
lens. 4 elements, all surfaces spherical. The plates at the end are filters and the cover glass of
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
| 1 | 7.82 | 2.6 | 22.9 | 20.16326 | 2.42907 | 1.61275 |
| 2 | 10.73 | 3.2 | 16.5 | 15.52315 | 8.51751 | 0.19996 |
| 3 | 23.55 | 5 | 7.5 | 2.07349 | 21.98237 | 0.19997 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.9283 | 1.011 | 1.88300 / 40.76 | element 1 |
| 2 | 8.5547 | 0.3932 | air |  |
| 3 | 8.7336 | 3.9684 | 1.68893 / 31.08 | element 2 |
| 4 | 94.0338 | d4 | air |  |
| 5 | infinity | 1.0502 | air | stop |
| 6 | infinity | 11.8703 | gradient | element 3 |
| 7 | 5.0684 | d7 | air |  |
| 8 | 21.3858 | 2.4007 | 1.60300 / 65.44 | element 4 |
| 9 | -19.6447 | d9 | air |  |
| 10 | infinity | 2.02 | 1.51633 / 64.14 | filter or cover plate |
| 11 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 12 | infinity | 1.6 | air |  |
| 13 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 14 | infinity | 1.1586 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58 | -6.0000E-03 | 2.0040E-05 |
| 1 | 0.6563 | 1.57652 | -5.9775E-03 | 1.9965E-05 |
| 1 | 0.4861 | 1.58812 | -6.0525E-03 | 2.0216E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.82 | mm | 0.0313 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 10.73 | mm | 0.0429 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 23.55 | mm | 0.0942 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | back focal distance | position 1 | 1.1586 | mm | 0.004 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the table prints the focal lengths 7.82, 10.73, 23.55 mm, the table of spaces 7.82,
  10.78, 23.55 mm. The calculated ones are 7.826, 10.731, 23.546 mm, so the head is right.
- Traced with the gradient (the rod cut into 24 slices): focal length 7.826, 10.731, 23.546 mm,
  image 1.1607, 1.1231, 1.1041 mm behind the last surface. The table prints 1.1586 mm.
- The patent prints 23 degrees for the full field of the middle position. Here it is 33 degrees:
  then the picture is as large as at the other two positions (3.1 to 3.3 mm from the axis).
- The printed N2 (2.0040E-5 at the d line, and the same power at the other wavelengths) leaves a
  blur of 0.2 to 0.6 mm at the rim of the pupil. With E-6 instead of E-5 it would be 0.02 to 0.08
  mm. This is not proven, so the printed numbers are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
