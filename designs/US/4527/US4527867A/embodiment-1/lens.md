# Zoom lens, 16 elements, 28.8 to 97 mm, f/4

- lens: US4527867A/embodiment-1
- source: US4527867A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 97
- f_number: 4
- half_field_deg: 38.45 to 12.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Wide angle zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 28.8 to 97 mm at f/4, with a half field of 38.45 to
12.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 38.45 | 38.244 | 3.483 | 13.686 | 0.769 | 41.9235 |
| 2 | 52.855 | 4 | not given | 13.878 | 13.045 | 8.905 | 5.551 | 41.93192 |
| 3 | 97 | 4 | 12.07 | 1.032 | 27.185 | 1.835 | 12.62 | 41.93401 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.892 | 4.4 | 1.5168 / 64.2 | element 1 |
| 2 | -452.755 | 0.1 | air |  |
| 3 | 131.827 | 2 | 1.713 / 53.94 | element 2 |
| 4 | 38.599 | 7.24 | air |  |
| 5 | -148.116 | 3.47 | 1.84666 / 23.83 | element 3 |
| 6 | -56.656 | 1.5 | 1.755 / 52.33 | element 4 |
| 7 | 78.269 | d7 | air |  |
| 8 | 86.994 | 4.43 | 1.6968 / 55.46 | element 5 |
| 9 | -41.1 | 1.1 | 1.84666 / 23.83 | element 6 |
| 10 | -136.98 | 0.1 | air |  |
| 11 | 138.499 | 3.22 | 1.5168 / 64.2 | element 7 |
| 12 | -68.497 | 0.1 | air |  |
| 13 | 27.471 | 3.8 | 1.5168 / 64.2 | element 8 |
| 14 | 74.306 | d14 | air |  |
| 15 | 94.094 | 1 | 1.5168 / 64.2 | element 9 |
| 16 | 42.714 | 1.9 | air |  |
| 17 | -32.495 | 1 | 1.6968 / 55.46 | element 10 |
| 18 | 19.594 | 2.06 | 1.80518 / 25.46 | element 11 |
| 19 | 48.43 | d19 | air |  |
| 20 | infinity | 3.92 | 1.744 / 44.87 | element 12 |
| 21 | -29.14 | 0.1 | air |  |
| 22 | 70.894 | 7.5 | 1.58913 / 61.25 | element 13 |
| 23 | -21.126 | 1.1 | 1.80518 / 25.46 | element 14 |
| 24 | infinity | d24 | air |  |
| 25 | 265.754 | 1.2 | 1.713 / 53.94 | element 15 |
| 26 | 54.449 | 3.4 | 1.68893 / 31.16 | element 16 |
| 27 | -302.512 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 52.855 | mm | 0.211 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the radius of surface 7 is printed as 73.269 and taken as 78.269, and the
  first value of d7 is printed as 83.244 and taken as 38.244. The printed focal length of the first
  group (-45), all three focal lengths and a fixed image place then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
