# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4235521A/embodiment-3
- source: US4235521A
- example: Embodiment 3 in text.md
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
- Stop: 11.455 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.686 | 8.44 | 1.788 / 47.43 | element 1 |
| 2 | 85.756 | 2.19 | air |  |
| 3 | -236.675 | 3.13 | 1.71736 / 29.51 | element 2 |
| 4 | 46.799 | 5.88 | air |  |
| 5 | 77.718 | 7.56 | 1.7859 / 44.18 | element 3 |
| 6 | -56.705 | 3.75 | 1.68893 / 31.08 | element 4 |
| 7 | -180.584 | 22.91 | air |  |
| 8 | -21.841 | 2.28 | 1.697 / 48.51 | element 5 |
| 9 | -29.745 | 0.31 | air |  |
| 10 | -115.761 | 5.25 | 1.72342 / 37.95 | element 6 |
| 11 | -92.437 | 43.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 43.63 | mm | 0.6 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives 60 to 70 degrees for the whole field of these lenses; the smaller number is
  used.
- Stop: the text says that the diaphragm stands between the front group (lenses 1 to 3) and the rear
  group, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
