# Zoom lens, 13 elements, 4.63 to 54.69 mm, f/1.85 to 2.26

- lens: US5388004A/example-2
- source: US5388004A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.63 to 54.69
- f_number: 1.85 to 2.26
- half_field_deg: 34.935 to 3.115
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Wide angle high magnification zoom lens having
fixed group with positive refractive power". It has 13 elements with spherical surfaces only. The
focal length is 4.63 to 54.69 mm at f/1.85 to 2.26, with a half field of 34.935 to 3.115 degrees.
The table gives 6 positions.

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
| 1 | 4.63 | 1.85 | 34.935 | 0.6 | 24.4 | 1 | 6.28 | 5.62 | 2.00355 | infinity |
| 2 | 14.67 | not given | not given | 11.81 | 12.73 | 1.45 | 3.4 | 8.5 | 2.00994 | infinity |
| 3 | 54.69 | 2.26 | 3.115 | 19.36 | 3 | 3.64 | 5.86 | 6.05 | 1.999262 | infinity |
| 4 | 4.63 | not given | not given | 0.6 | 24.4 | 1 | 6.25 | 5.65 | 1.99458 | 1000 |
| 5 | 14.836 | not given | not given | 11.81 | 12.58 | 1.6 | 3.3 | 8.6 | 2.01198 | 1000 |
| 6 | 56.36 | not given | not given | 19.36 | 2.64 | 4 | 3.16 | 8.74 | 2.01506 | 1000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.262 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 25.584 | 6.8 | 1.58913 / 61.2 | element 2 |
| 3 | -161.533 | 0.2 | air |  |
| 4 | 21.787 | 4.1 | 1.6968 / 55.5 | element 3 |
| 5 | 62.315 | d5 | air |  |
| 6 | 111.811 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 6.837 | 3.7 | air |  |
| 8 | -18.265 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 9.544 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 158.255 | d10 | air |  |
| 11 | 50.836 | 1.85 | 1.62299 / 58.2 | element 7 |
| 12 | -26.19 | 0.2 | air |  |
| 13 | 11.557 | 2.8 | 1.48749 / 70.2 | element 8 |
| 14 | -29.187 | d14 | air |  |
| 15 | -17.629 | 0.65 | 1.6968 / 55.5 | element 9 |
| 16 | 17.521 | d16 | air |  |
| 17 | 30.74 | 2.3 | 1.6968 / 55.5 | element 10 |
| 18 | -26.225 | 0.2 | air |  |
| 19 | 13.237 | 0.6 | 1.84666 / 23.8 | element 11 |
| 20 | 6.467 | 3.9 | 1.58913 / 61.2 | element 12 |
| 21 | 99.517 | d21 | air |  |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 14.67 | mm | 0.0587 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 54.69 | mm | 0.219 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between the second and the third lens group, without a number.
- The last positions are the printed spaces for an object at 1 m. Their focal lengths are
  calculated. The table prints a new space C (d14) but not the space in front of the third group:
  that group moves, so d10 is shortened by the same amount. The image then stays in place within
  0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
