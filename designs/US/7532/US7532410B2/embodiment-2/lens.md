# Zoom lens, 12 elements, 14.67 to 17.61 mm, f/1.6 to 1.83

- lens: US7532410B2/embodiment-2
- source: US7532410B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 14.67 to 17.61
- f_number: 1.6 to 1.83
- half_field_deg: 28.7 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Projecting zoom lens and projection type display
device". It has 12 elements with spherical surfaces only. The focal length is 14.67 to 17.61 mm at
f/1.6 to 1.83, with a half field of 28.7 to 24.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d14 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.67 | 1.6 | 28.7 | 8.13 | 22.71 | 0.98 | 0.97 | -0.106107 |
| 2 | 17.61 | 1.83 | 24.4 | 2.67 | 20.83 | 7.62 | 1.68 | -0.160168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.205 | 4.37 | 1.713 / 53.9 | element 1 |
| 2 | -536.909 | 0.2 | air |  |
| 3 | 40.484 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 15.541 | 6.93 | air |  |
| 5 | -33.76 | 1.5 | 1.8061 / 33.3 | element 3 |
| 6 | 33.76 | 7.32 | air |  |
| 7 | -47.203 | 2.9 | 1.6727 / 32.2 | element 4 |
| 8 | -25.874 | d8 | air |  |
| 9 | 54.586 | 3.5 | 1.8061 / 33.3 | element 5 |
| 10 | -82.783 | d10 | air |  |
| 11 | 186.153 | 1.1 | 1.84666 / 23.8 | element 6 |
| 12 | 45.957 | 0.9 | air |  |
| 13 | 44.322 | 4.1 | 1.60311 / 60.6 | element 7 |
| 14 | -33.392 | d14 | air |  |
| 15 | 23.364 | 1.2 | 1.51742 / 52.2 | element 8 |
| 16 | 15.553 | 4.89 | air |  |
| 17 | -14.025 | 1.2 | 1.8061 / 33.3 | element 9 |
| 18 | 38.557 | 5.95 | 1.6516 / 58.5 | element 10 |
| 19 | -22.481 | 0.2 | air |  |
| 20 | 150.568 | 4.57 | 1.60311 / 60.6 | element 11 |
| 21 | -31.843 | d21 | air |  |
| 22 | 53.254 | 4.86 | 1.60311 / 60.6 | element 12 |
| 23 | -53.254 | 11 | air |  |
| 24 | infinity | 24.2 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.67 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.61 | mm | 0.0704 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
