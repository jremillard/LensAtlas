# Reproduction lens, 8 elements, 100 mm, f/2

- lens: US4057328A/embodiment-3
- source: US4057328A
- example: Embodiment 3 in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 25.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.3825 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.24 | 9.628 | 1.658 / 57.3 | element 1 |
| 2 | 86.542 | 1.328 | air |  |
| 3 | 29.19 | 7.835 | 1.651 / 56.2 | element 2 |
| 4 | 45.43 | 0.332 | air |  |
| 5 | 30.932 | 2.656 | 1.807 / 35.4 | element 3 |
| 6 | 17.784 | 7.304 | air |  |
| 7 | 63.751 | 3.187 | 1.498 / 66.8 | element 4 |
| 8 | 87.125 | 8.765 | air |  |
| 9 | -75.216 | 3.187 | 1.498 / 66.8 | element 5 |
| 10 | -68.547 | 6.64 | air |  |
| 11 | -18.527 | 2.656 | 1.755 / 27.5 | element 6 |
| 12 | -33.967 | 7.038 | 1.67 / 57.3 | element 7 |
| 13 | -23.101 | 1.328 | air |  |
| 14 | -103.892 | 5.312 | 1.678 / 55.3 | element 8 |
| 15 | -43.949 | 57.75574 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| f3 | focal length of the third lens component | surfaces 7 to 8 | 456.5 | mm | 0.5 | printed | Embodiment 3 in text.md |
| f4 | focal length of the fourth lens component | surfaces 9 to 10 | 1339.6 | mm | 0.8 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it lies between the third and the fourth lens component. The middle of
  that space is taken, as in Embodiment 2.
- The lens is made for enlarging: the picture that is enlarged lies behind the last surface. The
  table gives no magnification, so the focus here is for an object at infinity, and the spherical
  aberration there is not that of the use.
- The patent counts the thin air space inside the second component as d4' and its rear face as r4'.
  Here these are surfaces 4 and 5, and all later numbers are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
