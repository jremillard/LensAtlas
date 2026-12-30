# Zoom lens, 13 elements, 1 to 5.56 mm, f/1.8 to 2.4

- lens: US5134524A/example-5
- source: US5134524A
- example: Example 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 13
elements with spherical surfaces only. The focal length is 1 to 5.56 mm at f/1.8 to 2.4, with a half
field of 24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.1 | 1.3 | 0.67 | 0.8972474 |
| 2 | 2.48 | not given | not given | 1.84 | 0.57 | 0.49 | 1.084707 |
| 3 | 5.56 | 2.4 | 4.7 | 2.86 | 0.14 | 0.96 | 0.6167325 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.35 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.616 | 0.526 | 1.51633 / 64.1 | element 2 |
| 3 | -11.787 | 0.021 | air |  |
| 4 | 3.011 | 0.354 | 1.65844 / 50.9 | element 3 |
| 5 | 11.186 | d5 | air |  |
| 6 | 3.666 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 0.772 | 0.258 | air |  |
| 8 | -0.909 | 0.086 | 1.51835 / 60.3 | element 5 |
| 9 | 1.309 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | -5.468 | d10 | air |  |
| 11 | infinity | 0.14 | air | stop |
| 12 | 4.106 | 0.311 | 1.71299 / 53.8 | element 7 |
| 13 | -1.894 | 0.075 | air |  |
| 14 | -1.36 | 0.086 | 1.84666 / 23.9 | element 8 |
| 15 | -2.814 | 0.016 | air |  |
| 16 | 1.578 | 0.204 | 1.51633 / 64.1 | element 9 |
| 17 | 2.884 | d17 | air |  |
| 18 | 3.806 | 0.086 | 1.80518 / 25.4 | element 10 |
| 19 | 1.644 | 0.078 | air |  |
| 20 | 5.784 | 0.268 | 1.62299 / 58.1 | element 11 |
| 21 | -2.107 | 0.016 | air |  |
| 22 | 1.982 | 0.258 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | 0.537 | air |  |
| 24 | infinity | 0.645 | 1.51633 / 64.1 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 2.48 | mm | 0.00992 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 5.56 | mm | 0.0222 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of D5 is printed as 1.10. With 0.10 the focal length is 1.000; the neighboring
  examples have 0.09 to 0.13.
- The table was read by an AI from the text of the patent and traced before it was taken.
