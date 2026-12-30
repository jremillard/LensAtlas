# Zoom lens, 10 elements, 100 to 186.8 mm, f/4.6 to 5.7

- lens: US4735493A/example-3
- source: US4735493A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 186.8
- f_number: 4.6 to 5.7
- half_field_deg: 41.1 to 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 100 to 186.8 mm at f/4.6 to 5.7,
with a half field of 41.1 to 24.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.6 | 41.1 | 58.902 | 36.912 | 148.875867 |
| 2 | 144.4 | not given | not given | 23 | 18.781 | 193.783933 |
| 3 | 186.8 | 5.7 | 24.5 | 5.886 | 9.63 | 234.506226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 358.929 | 10.85 | 1.72 / 42 | element 1 |
| 2 | 1906.04 | 0.39 | air |  |
| 3 | 309.12 | 5.2 | 1.83481 / 42.7 | element 2 |
| 4 | 62.268 | 25.68 | air |  |
| 5 | -780.765 | 4.82 | 1.7859 / 44.2 | element 3 |
| 6 | 104.95 | 6.18 | air |  |
| 7 | 98.51 | 15.28 | 1.84666 / 23.9 | element 4 |
| 8 | 695.002 | d8 | air |  |
| 9 | 259.565 | 19.29 | 1.6968 / 55.5 | element 5 |
| 10 | -81.69 | 5.22 | 1.80518 / 25.4 | element 6 |
| 11 | -231.213 | d11 | air |  |
| 12 | 70.148 | 21.73 | 1.7432 / 49.3 | element 7 |
| 13 | -3587.468 | 9.19 | air |  |
| 14 | -125.55 | 3.85 | 1.60738 / 56.8 | element 8 |
| 15 | 77.55 | 2.1 | air |  |
| 16 | 247.626 | 4.45 | 1.834 / 37.2 | element 9 |
| 17 | 53.13 | 13.6 | 1.51633 / 64.1 | element 10 |
| 18 | -69.622 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 144.4 | mm | 0.578 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 186.8 | mm | 0.747 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group
  (surface 12 on) and moves with it.
