# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4235521A/embodiment-1
- source: US4235521A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.28 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.264 | 7.35 | 1.788 / 47.43 | element 1 |
| 2 | 57.161 | 3.09 | air |  |
| 3 | -277.429 | 2.94 | 1.78472 / 25.71 | element 2 |
| 4 | 54.228 | 4.47 | air |  |
| 5 | 45.437 | 3.39 | 1.8044 / 39.62 | element 3 |
| 6 | 27.309 | 10.8 | 1.72 / 46.03 | element 4 |
| 7 | -185.983 | 16.56 | air |  |
| 8 | -18.491 | 2.94 | 1.804 / 46.57 | element 5 |
| 9 | -32.533 | 2.98 | air |  |
| 10 | -188.491 | 5 | 1.7495 / 35.27 | element 6 |
| 11 | -84.671 | 38.85 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 38.85 | mm | 0.6 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives 60 to 70 degrees for the whole field of these lenses; the smaller number is
  used.
- Stop: the text says that the diaphragm stands between the front group (lenses 1 to 3) and the rear
  group, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
