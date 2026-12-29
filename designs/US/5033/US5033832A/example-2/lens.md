# Zoom lens, 12 elements, 28.9 to 78.01 mm, f/4 to 8.2

- lens: US5033832A/example-2
- source: US5033832A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.01
- f_number: 4 to 8.2
- half_field_deg: 37.3 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "High zoom-ratio lens system for covering
wide angle for compact camera". It has 12 elements with spherical surfaces only. The focal length is
28.9 to 78.01 mm at f/4 to 8.2, with a half field of 37.3 to 15.2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 37.3 | 3.5 | 10.91 | 8.538358 |
| 2 | 50 | 6.3 | 23 | 9.89 | 5.47 | 26.144641 |
| 3 | 78.01 | 8.2 | 15.2 | 16.38 | 2.3 | 46.243948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30 | 3.51 | air |  |
| 3 | 36.202 | 7.08 | 1.58913 / 61.2 | element 2 |
| 4 | -33.947 | 0.1 | air |  |
| 5 | 43.636 | 3.04 | 1.51633 / 64.1 | element 3 |
| 6 | -556.668 | d6 | air |  |
| 7 | -24.946 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 14.033 | 3.98 | 1.80518 / 25.4 | element 5 |
| 9 | -52.172 | 0.6 | air |  |
| 10 | -26.069 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | -39.868 | 3.49 | air |  |
| 12 | 27.017 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -9.836 | 1.35 | 1.80518 / 25.4 | element 8 |
| 14 | -17.942 | 0.1 | air |  |
| 15 | 1486.734 | 2 | 1.6968 / 55.5 | element 9 |
| 16 | -31.968 | d16 | air |  |
| 17 | -23.032 | 2.6 | 1.80518 / 25.4 | element 10 |
| 18 | -16.225 | 2.66 | air |  |
| 19 | -19.823 | 1.4 | 1.834 / 37.2 | element 11 |
| 20 | -33.986 | 3.84 | air |  |
| 21 | -12.163 | 1.4 | 1.804 / 46.6 | element 12 |
| 22 | -52.931 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.55 | mm | 0.0342 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.16 | mm | 0.105 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 78.01 | mm | 0.312 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.28 | mm | 0.185 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the second lens group, so between surfaces 16 and 17, and
  moves with that group. Its distance is not printed.
