# Telephoto lens, 8 elements, 1 mm, f/3.2

- lens: US6600609B2/table-8
- source: US6600609B2
- example: Table 8 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.2
- half_field_deg: 13.1
- wavelength_um: 0.5461
- reading: AI

## Description

A telephoto lens by Fuji Photo Film Optical Co., Ltd. from the patent "Inner-focus-type lens". It
has 8 elements with spherical surfaces only. The focal length is 1 mm at f/3.2, with a half field of
13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.43421 | 0.07249 | 1.79226 / 47.4 | element 1 |
| 2 | 1.35176 | 0.00362 | air |  |
| 3 | 0.73181 | 0.10903 | 1.80689 / 24.6 | element 2 |
| 4 | 0.24698 | 0.02175 | air |  |
| 5 | 0.29572 | 0.05075 | 1.75844 / 52.4 | element 3 |
| 6 | 1.25058 | 0.029 | air |  |
| 7 | -2.12955 | 0.0145 | 1.56181 / 61.2 | element 4 |
| 8 | 0.18124 | 0.029 | 1.76255 / 31.7 | element 5 |
| 9 | 0.27597 | 0.23372 | air |  |
| 10 | 0.93143 | 0.06524 | 1.51357 / 50.9 | element 6 |
| 11 | -0.38702 | 0.029 | air |  |
| 12 | -0.26259 | 0.03562 | 1.76859 / 26.5 | element 7 |
| 13 | -1.12665 | 0.06835 | 1.80984 / 39.6 | element 8 |
| 14 | -0.33502 | 0.6127149 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 8 in text.md |
| f1 | focal length | surfaces 1 to 6 | 0.76 | mm | 0.002 | printed | Table 8 in text.md |
| f2 | focal length | surfaces 7 to 9 | -0.531 | mm | 0.002 | printed | Table 8 in text.md |
| f3 | focal length | surfaces 10 to 14 | 0.683 | mm | 0.002 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands between surface 9 and surface 10. Its place is not printed.
- The lengths are for a focal length of 1. The patent names 200 mm for film of 6 x 8 cm.
- The lens focuses with the group of surfaces 7 to 9. The patent draws aberrations for an object at
  8.5 times the focal length, but does not print the spaces for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
