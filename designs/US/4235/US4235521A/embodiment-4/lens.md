# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4235521A/embodiment-4
- source: US4235521A
- example: Embodiment 4 in text.md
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
- Stop: 9.69 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.923 | 7.81 | 1.755 / 52.33 | element 1 |
| 2 | 71.738 | 2.34 | air |  |
| 3 | -244.898 | 3.13 | 1.7495 / 35.27 | element 2 |
| 4 | 52.545 | 5.72 | air |  |
| 5 | 59.61 | 11.39 | 1.755 / 52.33 | element 3 |
| 6 | -50.947 | 3.75 | 1.69895 / 30.12 | element 4 |
| 7 | -196.964 | 19.38 | air |  |
| 8 | -20.926 | 3.13 | 1.6935 / 53.23 | element 5 |
| 9 | -33.687 | 0.31 | air |  |
| 10 | -165.646 | 4.35 | 1.69895 / 30.12 | element 6 |
| 11 | -98.231 | 43.31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 43.31 | mm | 0.6 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives 60 to 70 degrees for the whole field of these lenses; the smaller number is
  used.
- Stop: the text says that the diaphragm stands between the front group (lenses 1 to 3) and the rear
  group, without a distance.
- Table: r5 = 9.610, claim 6 has the right 59.610.
- The patent prints r10 = 98.231, in the table and in claim 6. With -98.231 the printed focal length
  and image distance follow. The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
