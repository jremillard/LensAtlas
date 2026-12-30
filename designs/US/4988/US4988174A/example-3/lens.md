# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.2 to 1.8

- lens: US4988174A/example-3
- source: US4988174A
- example: Example 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.2 to 1.8
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.6 mm at f/1.2 to 1.8, with a half field of 25.4 to 3.55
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 25.4 | 0.16 | 3.25 | 0.37 | 0.5375201 |
| 2 | 2.7 | not given | not given | 2.1 | 0.78 | 0.9 | 0.5349131 |
| 3 | 7.6 | 1.8 | 3.55 | 3.21 | 0.45 | 0.12 | 0.5363956 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1 | 0.21 | 1.80518 / 25.4 | element 1 |
| 2 | 4.869 | 0.79 | 1.60311 / 60.7 | element 2 |
| 3 | -11.992 | 0.02 | air |  |
| 4 | 3.964 | 0.45 | 1.6968 / 55.5 | element 3 |
| 5 | 10.483 | d5 | air |  |
| 6 | 20.812 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.637 | 0.44 | air |  |
| 8 | -2.01 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.01 | 0.29 | 1.84666 / 23.9 | element 6 |
| 10 | -61.022 | d10 | air |  |
| 11 | -3.437 | 0.12 | 1.6968 / 55.5 | element 7 |
| 12 | -30.932 | d12 | air |  |
| 13 | 14.757 | 0.51 | 1.60311 / 60.7 | element 8 |
| 14 | -2.751 | 0.11 | air |  |
| 15 | infinity | 0.22 | air | stop |
| 16 | 3.265 | 0.46 | 1.63854 / 55.4 | element 9 |
| 17 | -7.092 | 0.14 | air |  |
| 18 | -2.909 | 0.13 | 1.80518 / 25.4 | element 10 |
| 19 | 28.191 | 0.02 | air |  |
| 20 | 2.328 | 0.46 | 1.65844 / 50.9 | element 11 |
| 21 | -28.203 | 1.18 | air |  |
| 22 | 15.118 | 0.09 | 1.834 / 37.2 | element 12 |
| 23 | 1.421 | 0.11 | air |  |
| 24 | 3.649 | 0.26 | 1.51633 / 64.1 | element 13 |
| 25 | -3.649 | 0.02 | air |  |
| 26 | 1.761 | 0.3 | 1.62299 / 58.2 | element 14 |
| 27 | infinity | 0.56 | air |  |
| 28 | infinity | 0.67 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 2.7 | mm | 0.0108 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
