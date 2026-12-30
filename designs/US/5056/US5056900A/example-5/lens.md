# Zoom lens, 14 elements, 1 to 5.7 mm, f/2 to 2.42

- lens: US5056900A/example-5
- source: US5056900A
- example: Example 5 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.42
- half_field_deg: 23.2 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.7 mm at f/2 to 2.42, with a half field of 23.2 to 4.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 23.2 | 0.11 | 2 | 0.2 | 0.8714065 |
| 2 | 2.85 | not given | not given | 1.42 | 0.42 | 0.47 | 0.8727929 |
| 3 | 5.7 | 2.42 | 4.3 | 1.94 | 0.25 | 0.12 | 0.8694292 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.766 | 0.131 | 1.80518 / 25.4 | element 1 |
| 2 | 2.968 | 0.585 | 1.51633 / 64.1 | element 2 |
| 3 | -6.02 | 0.02 | air |  |
| 4 | 2.336 | 0.282 | 1.60311 / 60.7 | element 3 |
| 5 | 5.996 | d5 | air |  |
| 6 | 8.529 | 0.08 | 1.6968 / 55.5 | element 4 |
| 7 | 1.095 | 0.272 | air |  |
| 8 | -1.317 | 0.07 | 1.6968 / 55.5 | element 5 |
| 9 | 1.317 | 0.252 | 1.84666 / 23.9 | element 6 |
| 10 | 57.505 | d10 | air |  |
| 11 | -2.356 | 0.08 | 1.6968 / 55.5 | element 7 |
| 12 | -35.687 | d12 | air |  |
| 13 | 6.517 | 0.272 | 1.71299 / 53.8 | element 8 |
| 14 | -2.233 | 0.333 | air |  |
| 15 | infinity | 0.182 | air | stop |
| 16 | 3.944 | 0.242 | 1.62299 / 58.1 | element 9 |
| 17 | -5.33 | 0.118 | air |  |
| 18 | -1.62 | 0.09 | 1.80518 / 25.4 | element 10 |
| 19 | -12.394 | 0.015 | air |  |
| 20 | 4.276 | 0.262 | 1.67003 / 47.3 | element 11 |
| 21 | -2.993 | 1.338 | air |  |
| 22 | 1.825 | 0.07 | 1.80518 / 25.4 | element 12 |
| 23 | 1.201 | 0.072 | air |  |
| 24 | 2.19 | 0.242 | 1.65844 / 50.9 | element 13 |
| 25 | -4.004 | 0.505 | air |  |
| 26 | infinity | 0.606 | 1.51633 / 64.1 | element 14 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.008 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.008 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end.
- The text prints F-number and field for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
