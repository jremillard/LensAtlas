# Zoom lens with a gradient index element for an electronic camera, 6 elements, 4.75 to 13.94 mm, f/2.7 to 4.8

- lens: US6163410A/embodiment-5
- source: US6163410A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 13.94
- f_number: 2.7 to 4.8
- half_field_deg: 35.5 to 12.1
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.7 | 35.5 | 11.45422 | 3.98909 | 2.2049 |
| 2 | 8.67 | 3.8 | 20.25 | 5.39034 | 5.0427 | 7.18586 |
| 3 | 13.94 | 4.8 | 12.1 | 1 | 11.13732 | 5.47117 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.4949 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | -33.3209 | 0.2 | air |  |
| 3 | -61.1954 | 0.8 | 1.81600 / 46.62 | element 2 |
| 4 | 5.4615 | 2.0212 | air |  |
| 5 | 6.3586 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 7.8635 | d6 | air |  |
| 7 | infinity | 3.4695 | gradient | element 4 |
| 8 | infinity | 3.4695 | gradient | stop, second half of the rod |
| 9 | infinity | d9 | air |  |
| 10 | 6.7708 | 0.7997 | 1.84666 / 23.78 | element 5 |
| 11 | 4.5573 | d11 | air |  |
| 12 | 26.7807 | 1.8 | 1.81600 / 46.62 | element 6 |
| 13 | -11.917 | 0.1999 | air |  |
| 14 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 15 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | 1.1419 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -8.3994E-03 | 6.9866E-06 |
| 1 | 0.6563 | 1.792 | -8.3821E-03 | 6.9866E-06 |
| 1 | 0.4861 | 1.81867 | -8.4397E-03 | 6.9866E-06 |
| 1 | 0.4358 | 1.83483 | -8.4356E-03 | 6.9866E-06 |
| 1 | 0.5461 | 1.8063 | -8.4145E-03 | 6.9866E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.67 | mm | 0.0347 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 13.94 | mm | 0.0558 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | back focal distance | position 1 | 1.1419 | mm | 0.004 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 4.746, 8.666, 13.940 mm, image
  1.1426, 1.1323, 1.1407 mm behind the last surface. The table prints 1.1419 mm.
- The patent prints 1.61800 / 46.62 for element 2. The index has a wrong digit: 1.81600 / 46.62 is
  the glass that the same patent uses elsewhere, and with it the focal lengths and the image
  distance agree with the printed ones at all three positions. With 1.61800 the focal length would
  be 6.12 instead of 4.75 mm.
- The stop lies "nearly in the middle" of the rod with the gradient. Here it is put exactly in the
  middle, so the rod has two rows. In the real lens two stops, one at each end of the rod, do its
  work.
- The table was read by an AI from the text of the patent and traced before it was taken.
