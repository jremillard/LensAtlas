# Wide-angle lens, 7 elements, 3.346 mm, f/2.04

- lens: US11899171B2/table-9
- source: US11899171B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.346
- f_number: 2.04
- half_field_deg: 50.15
- wavelength_um: 0.555
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements with spherical surfaces only. The focal length is 3.346 mm at f/2.04, with a half
field of 50.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.223 | 0.433 | 1.546 / 56.095 | element 1 |
| 2 | -2.885 | 0.041 | air |  |
| 3 | 1.752 | 0.238 | 1.619 / 25.96 | element 2 |
| 4 | 1.505 | 0.349 | air |  |
| 5 | 15.354 | 0.919 | 1.546 / 56.095 | element 3, stop |
| 6 | -2.227 | 0.262 | air |  |
| 7 | -2.98 | 0.253 | 1.678 / 19.246 | element 4 |
| 8 | -7.004 | 0.341 | air |  |
| 9 | -1.663 | 0.363 | 1.57 / 37.357 | element 5 |
| 10 | -3.91 | 0.03 | air |  |
| 11 | 1.291 | 0.576 | 1.546 / 56.095 | element 6 |
| 12 | -22.198 | 0.438 | air |  |
| 13 | 1.536 | 0.23 | 1.546 / 56.095 | element 7 |
| 14 | 0.798 | 0.345 | air |  |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.346 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.083 | mm | 0.0887 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.401 | mm | 0.219 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.853 | mm | 0.0628 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.254 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.15 deg | 4 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- All 14 lens surfaces are aspheric in the patent (Table 10), but the printed coefficients do not
  give a traceable lens (truncated or too coarse), so the surfaces are shown as spheres and image
  quality is not that of the patented design.
- **Doubtful value** `ih` (no ray gets through): ImgH 4.000 belongs to the aspheric design; with the
  surfaces as spheres the chief ray at 50.15 deg cannot be traced.
- Index: the patent does not say for which light it is. 4 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
