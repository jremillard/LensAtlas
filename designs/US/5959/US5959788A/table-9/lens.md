# Camera lens, 6 elements, 100 mm, f/4

- lens: US5959788A/table-9
- source: US5959788A
- example: Table 9 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 18.3
- magnification: -0.189
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens with small
chromatic aberration and image readout apparatus". It has 6 elements with spherical surfaces only.
The focal length is 100 mm at f/4, with a half field of 18.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 578.272 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.319 | 5.96 | 1.788 / 47.4 | element 1 |
| 2 | 205.002 | 0.28 | air |  |
| 3 | 27.678 | 10.2 | 1.5924 / 68.3 | element 2 |
| 4 | 50.033 | 0 | air |  |
| 5 | 50.033 | 2.37 | 1.71736 / 29.5 | element 3 |
| 6 | 23.363 | 31.43 | air |  |
| 7 | -19.495 | 2.38 | 1.62004 / 36.3 | element 4 |
| 8 | -56.477 | 0 | air |  |
| 9 | -56.477 | 7.57 | 1.7725 / 49.6 | element 5 |
| 10 | -28.464 | 1.82 | air |  |
| 11 | infinity | 7.35 | 1.5924 / 68.3 | element 6 |
| 12 | -65.279 | 71.10286 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: Table 10 prints a focal length of 1000 for this lens. The table gives 100.02,
  and all other lenses of the patent are listed for 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
