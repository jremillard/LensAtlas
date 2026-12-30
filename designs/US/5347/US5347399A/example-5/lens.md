# Zoom lens, 13 elements, 103 to 290 mm, f/4.6 to 5.8

- lens: US5347399A/example-5
- source: US5347399A
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290
- f_number: 4.6 to 5.8
- half_field_deg: 11.9 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 103 to 290 mm at f/4.6 to 5.8, with a
half field of 11.9 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.9 | 3.3 | 46.87 | 5 | 41.899287 |
| 2 | 180 | 4.9 | 6.8 | 18.53 | 25.39 | 11.24 | 41.908879 |
| 3 | 290 | 5.8 | 4.2 | 24.76 | 3.29 | 27.12 | 41.836335 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.272 | 8.28 | 1.58913 / 61.2 | element 1 |
| 2 | -250.572 | 0.22 | air |  |
| 3 | 97.769 | 8.86 | 1.48749 / 70.2 | element 2 |
| 4 | -170.931 | 2.75 | 1.80518 / 25.4 | element 3 |
| 5 | 426.713 | d5 | air |  |
| 6 | 333.338 | 7.55 | 1.80518 / 25.4 | element 4 |
| 7 | -49.683 | 1.65 | 1.6968 / 55.5 | element 5 |
| 8 | 49.683 | 5.11 | air |  |
| 9 | -49.683 | 1.65 | 1.7725 / 49.6 | element 6 |
| 10 | 254.959 | d10 | air |  |
| 11 | 74.594 | 5.01 | 1.62299 / 58.1 | element 7 |
| 12 | -133.319 | 0.22 | air |  |
| 13 | 44.776 | 6.56 | 1.48749 / 70.2 | element 8 |
| 14 | -87.296 | 1.65 | 1.80518 / 25.4 | element 9 |
| 15 | 285.895 | 51.21 | air |  |
| 16 | 48.179 | 3.51 | 1.51742 / 52.4 | element 10 |
| 17 | 947.658 | 2.05 | air |  |
| 18 | -37.981 | 1.65 | 1.7725 / 49.6 | element 11 |
| 19 | 37.981 | 5.3 | 1.68893 / 31.1 | element 12 |
| 20 | -143.018 | d20 | air |  |
| 21 | 55 | 4 | 1.51633 / 64.1 | element 13 |
| 22 | 64.484 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.92 | mm | 0.168 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.92 | mm | 0.168 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.92 | mm | 0.168 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
