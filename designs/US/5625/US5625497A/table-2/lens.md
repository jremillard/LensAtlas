# Camera lens, 7 elements, 5.31 mm, f/1.4

- lens: US5625497A/table-2
- source: US5625497A
- example: Table 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 1.4
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type standard lens
and wide angle lens". It has 7 elements with spherical surfaces only. The focal length is 5.31 mm at
f/1.4, with a half field of 28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.954 | 1 | 1.804 / 46.6 | element 1 |
| 2 | 3.89 | 1.32 | air |  |
| 3 | 52.299 | 2.47 | 1.51742 / 52.4 | element 2 |
| 4 | -18.963 | 0.88 | air |  |
| 5 | 7.505 | 2.42 | 1.7725 / 49.6 | element 3 |
| 6 | -9.7 | 0.7 | air |  |
| 7 | infinity | 1.66 | air | stop |
| 8 | -4.732 | 0.7 | 1.84666 / 23.8 | element 4 |
| 9 | 6.704 | 0.17 | air |  |
| 10 | 18.734 | 2.27 | 1.7725 / 49.6 | element 5 |
| 11 | -4.847 | 0.1 | air |  |
| 12 | 9.428 | 3.04 | 1.7725 / 49.6 | element 6 |
| 13 | -24.851 | 2.56 | air |  |
| 14 | infinity | 1.29 | 1.51633 / 64.1 | element 7 |
| 15 | infinity | -0.0009820801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints the last lens radius (surface 12 of the patent) as -12.851. With -24.851,
  the value of Table 5, which has the same rear lens group, the focal length is 5.303 mm and the
  image lies on the last plane, as the printed f_BP = 0 says; with -12.851 the focal length would be
  4.83 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
