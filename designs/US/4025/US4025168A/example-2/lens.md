# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4025168A/example-2
- source: US4025168A
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half
field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.2615 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 289.392 | 19.538 | 1.618 / 63.4 | element 1 |
| 2 | 1571.489 | 0.351 | air |  |
| 3 | 124.137 | 4.209 | 1.51633 / 64.1 | element 2 |
| 4 | 58.58 | 27.466 | air |  |
| 5 | 227.68 | 3.823 | 1.51823 / 59 | element 3 |
| 6 | 72.324 | 28.027 | air |  |
| 7 | infinity | 5.262 | 1.51633 / 64.1 | element 4 |
| 8 | infinity | 0.702 | air |  |
| 9 | 131.43 | 45.636 | 1.80518 / 25.4 | element 5 |
| 10 | -2280.062 | 10.523 | air |  |
| 11 | 449.881 | 30.518 | 1.7859 / 44.1 | element 6 |
| 12 | -118.956 | 5.648 | 1.80518 / 25.4 | element 7 |
| 13 | 145.38 | 14.663 | air |  |
| 14 | -285.05 | 4.209 | 1.80518 / 25.4 | element 8 |
| 15 | 209.766 | 29.606 | 1.7725 / 49.7 | element 9 |
| 16 | -105.195 | 0.351 | air |  |
| 17 | 267.581 | 21.608 | 1.83481 / 42.8 | element 10 |
| 18 | -370.142 | 133.794 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 133.794 | mm | 0.3 | printed | Example 2 in text.md |
| f_a | focal length of groups 1 to 3 | surfaces 1 to 8 | -130.24 | mm | 0.3 | printed | Example 2 in text.md |
| f_b | focal length of groups 1 to 5 | surfaces 1 to 13 | -244.404 | mm | 0.8 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness after surface r14 is missing in the text. -0 follows from the printed sum of all
  thicknesses (252.14); then the focal length, the image distance and the partial focal lengths are
  the printed ones.
- Surfaces 7 and 8 are the filter.
- Stop: the text says that the diaphragm is between the fourth and the fifth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
