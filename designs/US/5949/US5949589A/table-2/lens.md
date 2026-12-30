# Camera lens, 10 elements, 1 mm, f/3.5

- lens: US5949589A/table-2
- source: US5949589A
- example: Table 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus type lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with a half field of 33.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.524 | 0.3 | 1.70154 / 41.2 | element 1 |
| 2 | 7.266 | 0.008 | air |  |
| 3 | 1.679 | 0.175 | 1.76182 / 26.6 | element 2 |
| 4 | 0.961 | 0.21 | air |  |
| 5 | 1.995 | 0.121 | 1.72342 / 38 | element 3 |
| 6 | 0.856 | 0.217 | air |  |
| 7 | 5.909 | 0.102 | 1.72342 / 38 | element 4 |
| 8 | 0.947 | 0.343 | air |  |
| 9 | 12.955 | 0.272 | 1.84666 / 23.8 | element 5 |
| 10 | -2.902 | 0.393 | air |  |
| 11 | 18.44 | 0.786 | 1.48749 / 70.4 | element 6 |
| 12 | -1.195 | 1.569 | air |  |
| 13 | -2.378 | 0.346 | 1.48749 / 70.4 | element 7 |
| 14 | -0.743 | 0.121 | 1.84666 / 23.8 | element 8 |
| 15 | -1.643 | 0.081 | air |  |
| 16 | -5.33 | 0.259 | 1.62299 / 58.1 | element 9 |
| 17 | -1.731 | 0.008 | air |  |
| 18 | 2.849 | 0.285 | 1.62299 / 58.1 | element 10 |
| 19 | -6.493 | 0.699 | air |  |
| 20 | infinity | 1.345 | 1.5168 / 64.2 | plane plate |
| 21 | infinity | 0.0009152899 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_1R | focal length of surfaces 9 and 10 |  | 2.82 | mm | 0.02 | printed | printed ratio to the focal length, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index behind surface 13 is printed 1.78749 with the Abbe number 70.4 and
  taken as 1.48749, the glass with this Abbe number in the same table. With it the focal length is
  1.000 and the image lies on the last plane surface; as printed they are 0.72 and -0.57.
- The printed ratio of the focal length of the fifth lens to that of the whole lens, 2.82, follows
  from the table.
- The image lies on the last face of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
