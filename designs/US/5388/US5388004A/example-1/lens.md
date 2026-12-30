# Zoom lens, 13 elements, 4.63 to 54.8 mm, f/1.85 to 2.26

- lens: US5388004A/example-1
- source: US5388004A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.63 to 54.8
- f_number: 1.85 to 2.26
- half_field_deg: 34.845 to 3.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Wide angle high magnification zoom lens having
fixed group with positive refractive power". It has 13 elements with spherical surfaces only. The
focal length is 4.63 to 54.8 mm at f/1.85 to 2.26, with a half field of 34.845 to 3.11 degrees. The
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
| 1 | 4.63 | 1.85 | 34.845 | 0.6 | 24.4 | 1 | 6.21 | 6.12 | 2.004067 | infinity |
| 2 | 14.67 | not given | not given | 11.79 | 12.71 | 1.5 | 3.4 | 8.93 | 1.997565 | infinity |
| 3 | 54.8 | 2.26 | 3.11 | 19.36 | 3 | 3.64 | 5.94 | 6.4 | 1.995909 | infinity |
| 4 | 4.6283 | not given | not given | 0.6 | 24.4 | 1 | 6.19 | 6.14 | 2.00508 | 1000 |
| 5 | 54.995 | not given | not given | 19.36 | 3 | 3.64 | 3.12 | 9.21 | 1.99234 | 1000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.648 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 24.84 | 6.5 | 1.58913 / 61.2 | element 2 |
| 3 | -231.324 | 0.2 | air |  |
| 4 | 22.105 | 4.1 | 1.6968 / 55.5 | element 3 |
| 5 | 67.519 | d5 | air |  |
| 6 | 101.528 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 6.841 | 3.7 | air |  |
| 8 | -19.081 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 9.412 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 109.511 | d10 | air |  |
| 11 | 52.69 | 1.85 | 1.62299 / 58.2 | element 7 |
| 12 | -24.624 | 0.2 | air |  |
| 13 | 11.143 | 2.5 | 1.48749 / 70.2 | element 8 |
| 14 | -30.873 | d14 | air |  |
| 15 | -17.716 | 0.65 | 1.6968 / 55.5 | element 9 |
| 16 | 16.634 | d16 | air |  |
| 17 | 32.119 | 2.3 | 1.6968 / 55.5 | element 10 |
| 18 | -25.533 | 0.2 | air |  |
| 19 | 13.681 | 0.6 | 1.84666 / 23.8 | element 11 |
| 20 | 6.58 | 3.3 | 1.58913 / 61.2 | element 12 |
| 21 | 156.199 | d21 | air |  |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 14.67 | mm | 0.0587 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 54.8 | mm | 0.219 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between the second and the third lens group, without a number.
- d5 of the last position is printed as 49.36. Used here: 19.36, as in example 2. The focal length
  54.80 needs it.
- The last positions are the printed spaces for an object at 1 m. Their focal lengths are
  calculated. The middle one (d16 = 3.38, d21 = 8.95) is left out: with it the image would move by
  0.18 mm, while the others stay within 0.01 mm, so one of its numbers is a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
