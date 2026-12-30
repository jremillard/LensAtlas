# Zoom lens, 8 elements, 29 to 67.5 mm, f/4

- lens: US4711534A/numerical-data-1
- source: US4711534A
- example: Numerical data 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.5
- f_number: 4
- half_field_deg: 35.7 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens able to obtain focal lengths beyond
the zooming range". It has 8 elements with spherical surfaces only. The focal length is 29 to 67.5
mm at f/4, with a half field of 35.7 to 17.7 degrees. The table gives 3 positions.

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

| position | focal length | half field (deg) | d6 | d17 |
|---|---|---|---|---|
| 1 | 29 | 35.7 | 45.74 | 38.30707 |
| 2 | 36 | not given | 30.18 | 43.12961 |
| 3 | 67.5 | 17.7 | 0.11 | 64.82548 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.81 | 1.9 | 1.7725 / 49.6 | element 1 |
| 2 | 25.98 | 7.81 | air |  |
| 3 | 188.33 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 49.35 | 4.69 | air |  |
| 5 | 37.81 | 3.3 | 1.7552 / 27.5 | element 3 |
| 6 | 83.5 | d6 | air |  |
| 7 | 39.66 | 3.13 | 1.6968 / 55.5 | element 4 |
| 8 | -226.9 | 0.1 | air |  |
| 9 | 26.77 | 2.47 | 1.64 / 60.1 | element 5 |
| 10 | 118.54 | 1.7 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 28.08 | 2.2 | 1.60311 / 60.7 | element 6 |
| 13 | 31.43 | 1.9 | air |  |
| 14 | -118.62 | 5.44 | 1.80518 / 25.4 | element 7 |
| 15 | 19.16 | 4.84 | air |  |
| 16 | 186.41 | 2.79 | 1.62588 / 35.7 | element 8 |
| 17 | -31.51 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Numerical data 1 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | Numerical data 1 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | Numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
