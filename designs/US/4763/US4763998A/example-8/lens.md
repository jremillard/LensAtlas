# Zoom lens, 15 elements, 10.44 to 57.57 mm, f/1.2 to 1.7

- lens: US4763998A/example-8
- source: US4763998A
- example: Numerical Example 8 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.44 to 57.57
- f_number: 1.2 to 1.7
- half_field_deg: 28.2 to 5.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 10.44 to 57.57 mm at f/1.2 to 1.7, with a half field of
28.2 to 5.55 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.44 | 1.2 | 28.2 | 1.55 | 22.841 | 17.102 | 4.485 | 5.925917 |
| 2 | 57.57 | 1.7 | 5.55 | 21.27 | 3.121 | 2.844 | 18.743 | 5.929338 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.71 | 2.25 | 1.80518 / 25.4 | element 1 |
| 2 | 43.6 | 8.8 | 1.60311 / 60.7 | element 2 |
| 3 | -85.13 | 0.15 | air |  |
| 4 | 30.91 | 3.8 | 1.62299 / 58.2 | element 3 |
| 5 | 65.49 | d5 | air |  |
| 6 | 203.42 | 1.2 | 1.6968 / 55.5 | element 4 |
| 7 | 18.28 | 4.3 | air |  |
| 8 | -22.25 | 1.05 | 1.6968 / 55.5 | element 5 |
| 9 | 22.26 | 3.2 | 1.84666 / 23.9 | element 6 |
| 10 | 175.74 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 4913.99 | 3.3 | 1.7495 / 35.3 | element 7 |
| 13 | -34.63 | 0.15 | air |  |
| 14 | 37.25 | 6.2 | 1.62299 / 58.2 | element 8 |
| 15 | -24.96 | 1.18 | 1.84666 / 23.9 | element 9 |
| 16 | -61.95 | d16 | air |  |
| 17 | -21.24 | 1.2 | 1.5927 / 35.3 | element 10 |
| 18 | -480.1 | 8.2 | air |  |
| 19 | -449.16 | 4.55 | 1.713 / 53.8 | element 11 |
| 20 | -26.86 | 0.15 | air |  |
| 21 | 47.81 | 1.3 | 1.84666 / 23.9 | element 12 |
| 22 | 19.77 | 2.9 | air |  |
| 23 | 68.25 | 4.2 | 1.60311 / 60.7 | element 13 |
| 24 | -42.6 | 0.15 | air |  |
| 25 | 22.85 | 4.2 | 1.51633 / 64.1 | element 14 |
| 26 | 360.36 | 5 | air |  |
| 27 | infinity | 5 | 1.51633 / 64.1 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.44 | mm | 0.0418 | printed | Numerical Example 8 in text.md |
| f_2 | focal length | position 2 | 57.57 | mm | 0.23 | printed | Numerical Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
