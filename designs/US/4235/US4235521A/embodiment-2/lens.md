# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4235521A/embodiment-2
- source: US4235521A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.605 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.984 | 8.62 | 1.7725 / 49.6 | element 1 |
| 2 | 91.57 | 2.24 | air |  |
| 3 | -363.92 | 3.08 | 1.69895 / 30.12 | element 2 |
| 4 | 38.182 | 4.92 | air |  |
| 5 | 89.488 | 11.18 | 1.741 / 52.68 | element 3 |
| 6 | -112.502 | 17.21 | air |  |
| 7 | -22.028 | 4.98 | 1.6398 / 34.48 | element 4 |
| 8 | -31.264 | 0.32 | air |  |
| 9 | -129.517 | 7.1 | 1.7432 / 49.41 | element 5 |
| 10 | -97.491 | 47.98 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 47.98 | mm | 0.6 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives 60 to 70 degrees for the whole field of these lenses; the smaller number is
  used.
- Stop: the text says that the diaphragm stands between the front group (lenses 1 to 3) and the rear
  group, without a distance.
- The patent prints r8 = 31.264, in the table and in claim 4. With -31.264 the printed focal length
  (100), image distance (47.98) and focal length of lenses 4 and 5 (-232) follow. The minus sign was
  lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
