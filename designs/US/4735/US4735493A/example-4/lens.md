# Zoom lens, 11 elements, 100 to 186.9 mm, f/4.6 to 5.7

- lens: US4735493A/example-4
- source: US4735493A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 186.9
- f_number: 4.6 to 5.7
- half_field_deg: 41.1 to 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 100 to 186.9 mm at f/4.6 to 5.7,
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

| position | focal length | F-number | half field (deg) | d8 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.6 | 41.1 | 54.173 | 34.783 | 145.631949 |
| 2 | 144.5 | not given | not given | 20.822 | 13.164 | 190.311292 |
| 3 | 186.9 | 5.7 | 24.5 | 4.857 | 4.576 | 231.167017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 313.988 | 10.85 | 1.72342 / 38 | element 1 |
| 2 | 1013.132 | 0.39 | air |  |
| 3 | 263.21 | 5.2 | 1.834 / 37.2 | element 2 |
| 4 | 62.651 | 26.32 | air |  |
| 5 | -517.443 | 4.82 | 1.7725 / 49.6 | element 3 |
| 6 | 106.728 | 7.5 | air |  |
| 7 | 103.478 | 14.59 | 1.84666 / 23.9 | element 4 |
| 8 | 621.81 | d8 | air |  |
| 9 | 273.876 | 14.47 | 1.691 / 54.8 | element 5 |
| 10 | -88.399 | 5.22 | 1.76182 / 26.6 | element 6 |
| 11 | -251.918 | d11 | air |  |
| 12 | 70.302 | 19.31 | 1.72916 / 54.7 | element 7 |
| 13 | 769.139 | 14.89 | air |  |
| 14 | -124.708 | 3.85 | 1.62041 / 60.3 | element 8 |
| 15 | 93.761 | 2.1 | air |  |
| 16 | 394.762 | 4.45 | 1.834 / 37.2 | element 9 |
| 17 | 57.395 | 12.24 | 1.48749 / 70.1 | element 10 |
| 18 | -67.47 | 0.19 | air |  |
| 19 | 302.729 | 4.78 | 1.6516 / 58.6 | element 11 |
| 20 | -15917.5 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 144.5 | mm | 0.578 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 186.9 | mm | 0.748 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group
  (surface 12 on) and moves with it.
