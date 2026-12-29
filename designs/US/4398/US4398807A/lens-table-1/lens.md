# Zoom lens, 12 elements, 75.024 to 150.086 mm, f/3.5

- lens: US4398807A/lens-table-1
- source: US4398807A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 75.024 to 150.086
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 75.024 to 150.086 mm at f/3.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 75.024 | 3.5 | not given | 1.85 | 24.364 | 8.146 | 40.165484 |
| 2 | 106.106 | 3.5 | not given | 17.227 | 14.502 | 2.631 | 40.176843 |
| 3 | 150.086 | 3.5 | not given | 28.101 | 0.555 | 5.706 | 40.197734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.6 | 5.1 | 1.62041 / 60.3 | element 1 |
| 2 | -262.5 | 0.2 | air |  |
| 3 | 98.38 | 5.7 | 1.62041 / 60.3 | element 2 |
| 4 | -173.84 | 1.6 | 1.7552 / 27.5 | element 3 |
| 5 | 215.5 | d5 | air |  |
| 6 | -163.222 | 3.7 | 1.7847 / 26.1 | element 4 |
| 7 | -40.083 | 1.2 | 1.5168 / 64.2 | element 5 |
| 8 | 54 | 3.8 | air |  |
| 9 | -42 | 1.2 | 1.62041 / 60.3 | element 6 |
| 10 | 124.706 | d10 | air |  |
| 11 | 135.9 | 5.3 | 1.62041 / 60.3 | element 7 |
| 12 | -30.776 | 1.1 | 1.7552 / 27.5 | element 8 |
| 13 | -66.99 | d13 | air |  |
| 14 | 33.75 | 4.7 | 1.62041 / 60.3 | element 9 |
| 15 | 133.032 | 1 | air |  |
| 16 | -462.32 | 2.1 | 1.7552 / 27.5 | element 10 |
| 17 | 637 | 42 | air |  |
| 18 | -19.704 | 2 | 1.7495 / 34.96 | element 11 |
| 19 | -28.653 | 0.3 | air |  |
| 20 | 77.683 | 3.9 | 1.62588 / 35.6 | element 12 |
| 21 | -419.799 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.024 | mm | 0.3 | printed | lens table of Lens table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.165 | mm | 0.161 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 106.106 | mm | 0.424 | printed | lens table of Lens table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.165 | mm | 0.161 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 150.086 | mm | 0.6 | printed | lens table of Lens table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.165 | mm | 0.161 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
