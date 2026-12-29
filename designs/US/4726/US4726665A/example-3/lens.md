# Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5

- lens: US4726665A/example-3
- source: US4726665A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5 to 4.5
- half_field_deg: 32.3 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide-angle zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.5 to 4.5,
with a half field of 32.3 to 17.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 32.3 | 35.016 | 1.556 | 38.20918 |
| 2 | 68 | 4.5 | 17.3 | 1.5 | 19.024 | 38.212528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.281 | 1.65 | 1.834 / 37.2 | element 1 |
| 2 | 26.27 | 2.194 | air |  |
| 3 | 38.57 | 1.53 | 1.713 / 53.8 | element 2 |
| 4 | 26.854 | 2.828 | air |  |
| 5 | 26.721 | 4.358 | 1.80518 / 25.4 | element 3 |
| 6 | 54.812 | d6 | air |  |
| 7 | 30.936 | 3.025 | 1.713 / 53.8 | element 4 |
| 8 | -119.565 | 2.7 | air |  |
| 9 | 20.325 | 2.822 | 1.72 / 43.7 | element 5 |
| 10 | 154.724 | 0.533 | air |  |
| 11 | -101.896 | 4.157 | 1.80518 / 25.4 | element 6 |
| 12 | 16.057 | 5.458 | air |  |
| 13 | -56.447 | 2.006 | 1.68893 / 31.1 | element 7 |
| 14 | -24.281 | d14 | air |  |
| 15 | 74.503 | 1.5 | 1.51633 / 64.1 | element 8 |
| 16 | 60.914 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.212 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.212 | mm | 0.153 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the second lens component, which begins with surface 7.
- The patent prints d14 only for the first position (the page was checked), although the last lens
  is fixed and the lenses in front of it move. The 19.024 of position 2 is calculated so that the
  printed fB, 38.212, stays the same; the focal length then comes out as printed.
