# Zoom lens, 15 elements, 28.8 to 97 mm, f/4

- lens: US4527867A/embodiment-2
- source: US4527867A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 97
- f_number: 4
- half_field_deg: 38.39 to 12.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Wide angle zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 28.8 to 97 mm at f/4, with a half field of 38.39 to
12.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 38.39 | 33.439 | 3.461 | 15.078 | 1.298 | 45.12508 |
| 2 | 52.855 | 4 | not given | 12.311 | 13.834 | 9.892 | 6.484 | 45.12745 |
| 3 | 97 | 4 | 12.09 | 0.94 | 28.454 | 2.582 | 13.794 | 45.13408 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.185 | 3.7 | 1.65844 / 50.85 | element 1 |
| 2 | -791.524 | 0.1 | air |  |
| 3 | 111.059 | 2 | 1.713 / 53.94 | element 2 |
| 4 | 35.479 | 6.6 | air |  |
| 5 | -278.744 | 3.5 | 1.84666 / 23.83 | element 3 |
| 6 | -62.614 | 1.7 | 1.755 / 52.33 | element 4 |
| 7 | 63.443 | d7 | air |  |
| 8 | 88.653 | 4 | 1.755 / 52.33 | element 5 |
| 9 | -57.429 | 1.1 | 1.84666 / 23.83 | element 6 |
| 10 | 369.859 | 0.1 | air |  |
| 11 | 64.117 | 3.8 | 1.5168 / 64.2 | element 7 |
| 12 | -66.924 | 0.1 | air |  |
| 13 | 29.292 | 3.1 | 1.58913 / 61.25 | element 8 |
| 14 | 86.013 | d14 | air |  |
| 15 | -787.6826 | 1 | 1.5168 / 64.2 | element 9 |
| 16 | 85.17 | 1.9 | air |  |
| 17 | -35.626 | 1 | 1.6968 / 55.46 | element 10 |
| 18 | 19.359 | 2 | 1.80518 / 25.46 | element 11 |
| 19 | 41.92 | d19 | air |  |
| 20 | 249.057 | 3.9 | 1.744 / 44.87 | element 12 |
| 21 | -33.688 | 0.1 | air |  |
| 22 | 93.889 | 8 | 1.58904 / 52.93 | element 13 |
| 23 | -22.526 | 1.1 | 1.80518 / 25.46 | element 14 |
| 24 | -312.252 | d24 | air |  |
| 25 | -811.278 | 2.5 | 1.68893 / 31.16 | element 15 |
| 26 | -100.888 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 52.855 | mm | 0.211 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 15 is printed as -7876.826 and taken as -787.6826. The
  printed focal length of the third group (-24.4), all three focal lengths and a fixed image place
  then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
