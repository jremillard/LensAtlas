# Zoom lens, 10 elements, 36 to 68 mm, f/3.5

- lens: US4380375A/embodiment-2
- source: US4380375A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5
- half_field_deg: 32 to 17.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Wide angle zoom lens of two-group construction".
It has 10 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.5, with a
half field of 32 to 17.35 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 32 | 46.6 | 39.654574 |
| 2 | 68 | 3.5 | 17.35 | 0.4 | 56.87484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.38 | 1.5 | 1.65128 / 38.3 | element 1 |
| 2 | 31 | 4 | air |  |
| 3 | 68.274 | 1.6 | 1.6968 / 55.6 | element 2 |
| 4 | 35.7 | 2.6 | air |  |
| 5 | 63.36 | 1.6 | 1.79631 / 40.8 | element 3 |
| 6 | 54.8 | 2.5 | air |  |
| 7 | 35.21 | 4 | 1.79504 / 28.4 | element 4 |
| 8 | 73.869 | d8 | air |  |
| 9 | 39.2 | 4.1 | 1.62041 / 60.3 | element 5 |
| 10 | -131.135 | 2.6 | air |  |
| 11 | 22.305 | 6.05 | 1.62041 / 60.3 | element 6 |
| 12 | -170 | 1.25 | 1.62588 / 35.6 | element 7 |
| 13 | 82.75 | 1.1 | air |  |
| 14 | -111.578 | 5.35 | 1.79886 / 34 | element 8 |
| 15 | 19.3 | 3.05 | air |  |
| 16 | -44.728 | 3.9 | 1.62041 / 60.3 | element 9 |
| 17 | -23.5 | 0.1 | air |  |
| 18 | 36.254 | 1.95 | 1.66755 / 41.9 | element 10 |
| 19 | 61.695 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
