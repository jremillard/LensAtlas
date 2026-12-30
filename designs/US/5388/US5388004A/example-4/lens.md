# Zoom lens, 13 elements, 4.63 to 55.71 mm, f/2.06 to 2.5

- lens: US5388004A/example-4
- source: US5388004A
- example: Example 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.63 to 55.71
- f_number: 2.06 to 2.5
- half_field_deg: 35.05 to 3.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Wide angle high magnification zoom lens having
fixed group with positive refractive power". It has 13 elements with spherical surfaces only. The
focal length is 4.63 to 55.71 mm at f/2.06 to 2.5, with a half field of 35.05 to 3.08 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d21 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.06 | 35.05 | 0.6 | 24.4 | 1 | 6.36 | 5.76 | 1.999581 | infinity |
| 2 | 14.43 | not given | not given | 11.79 | 12.72 | 1.87 | 3.42 | 8.33 | 1.997561 | infinity |
| 3 | 55.71 | 2.5 | 3.08 | 19.36 | 3 | 6 | 4.37 | 5.4 | 1.997525 | infinity |
| 4 | 4.6456 | not given | not given | 0.6 | 24.4 | 1.1 | 6.37 | 5.65 | 2.01027 | 1000 |
| 5 | 14.478 | not given | not given | 11.79 | 12.72 | 2 | 3.23 | 8.38 | 2.00541 | 1000 |
| 6 | 55.645 | not given | not given | 19.36 | 3 | 7.5 | 1.7 | 6.56 | 1.99907 | 1000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.077 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 24.623 | 6.5 | 1.58913 / 61.2 | element 2 |
| 3 | -314.334 | 0.2 | air |  |
| 4 | 21.851 | 4.1 | 1.6968 / 55.5 | element 3 |
| 5 | 64.257 | d5 | air |  |
| 6 | 94.656 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 7.065 | 3.7 | air |  |
| 8 | -23.446 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 9.27 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 49.139 | d10 | air |  |
| 11 | 45.554 | 1.85 | 1.62299 / 58.2 | element 7 |
| 12 | -23.79 | 0.2 | air |  |
| 13 | 12.449 | 2.5 | 1.48749 / 70.2 | element 8 |
| 14 | -39.209 | d14 | air |  |
| 15 | -18.72 | 0.65 | 1.6968 / 55.5 | element 9 |
| 16 | 20.41 | d16 | air |  |
| 17 | 29.244 | 2.3 | 1.6968 / 55.5 | element 10 |
| 18 | -26.376 | 0.2 | air |  |
| 19 | 13.796 | 0.6 | 1.84666 / 23.8 | element 11 |
| 20 | 6.355 | 3.3 | 1.58913 / 61.2 | element 12 |
| 21 | 111.739 | d21 | air |  |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 14.43 | mm | 0.0577 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 55.71 | mm | 0.223 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between the second and the third lens group, without a number.
- The last positions are the printed spaces for an object at 1 m. Their focal lengths are
  calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
