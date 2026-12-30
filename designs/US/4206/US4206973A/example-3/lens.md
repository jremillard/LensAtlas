# Wide-angle lens, 9 elements, 100 mm, f/2.8

- lens: US4206973A/example-3
- source: US4206973A
- example: Example 3 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective".
It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.08 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.775 | 16.33 | 1.55963 / 61.2 | element 1 |
| 2 | 741.14 | 0.61 | air |  |
| 3 | 172.106 | 5.31 | 1.59551 / 39.2 | element 2 |
| 4 | 43.912 | 17.6 | air |  |
| 5 | 173.906 | 8.16 | 1.60342 / 38 | element 3 |
| 6 | 433.407 | 5.71 | air |  |
| 7 | 489.846 | 3.27 | 1.55963 / 61.2 | element 4 |
| 8 | 49.096 | 10.8 | air |  |
| 9 | 85.318 | 43.34 | 1.71736 / 29.5 | element 5 |
| 10 | -356.414 | 8.16 | air |  |
| 11 | 476.96 | 19 | 1.713 / 53.9 | element 6 |
| 12 | -78.214 | 4.29 | air |  |
| 13 | -84.221 | 4.9 | 1.80518 / 25.4 | element 7 |
| 14 | 157.638 | 4.01 | air |  |
| 15 | -265.306 | 10.28 | 1.6968 / 55.5 | element 8 |
| 16 | -68.231 | 0.61 | air |  |
| 17 | -560.154 | 9.15 | 1.6968 / 55.5 | element 9 |
| 18 | -130.765 | 147.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 147.6 | mm | 0.15 | printed | Example 3 in text.md |
| f_b | focal length of the group of lenses 1 to 4 | surfaces 1 to 8 | -62 | mm | 0.1 | printed | F_I in text.md |
| f_a | focal length of the group of lenses 1 to 3 | surfaces 1 to 6 | -213.2 | mm | 0.6 | printed | F_III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fifth and the sixth lens; its exact place in this space is
  not printed.
- Space 6 closes to 2.1 for a near object at 1/10 of its size.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
