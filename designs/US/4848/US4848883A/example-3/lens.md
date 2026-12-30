# Zoom lens, 18 elements, 200 to 600 mm, f/5.6

- lens: US4848883A/example-3
- source: US4848883A
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 200 to 600
- f_number: 5.6
- half_field_deg: 6.2 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system
having four lens groups". It has 18 elements with spherical surfaces only. The focal length is 200
to 600 mm at f/5.6, with a half field of 6.2 to 2.1 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d16 | d21 | d24 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 3.55 | 83.2 | 6.62 | 87.009953 |
| 2 | 600 | 5.6 | 2.1 | 52.09 | 0.93 | 40.35 | 86.987599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.623 | 11.5 | 1.48749 / 70.2 | element 1 |
| 2 | 372.429 | 2.5 | air |  |
| 3 | 432.073 | 5.3 | 1.64769 / 33.8 | element 2 |
| 4 | 162.144 | 3 | air |  |
| 5 | 191.984 | 10.6 | 1.497 / 81.6 | element 3 |
| 6 | -2433.363 | 63.58 | air |  |
| 7 | 225.527 | 8.7 | 1.68893 / 31.1 | element 4 |
| 8 | -426.91 | 3.7 | air |  |
| 9 | -243.039 | 4 | 1.7859 / 44.2 | element 5 |
| 10 | 176.697 | 30.76 | air |  |
| 11 | 896.879 | 7.9 | 1.497 / 81.6 | element 6 |
| 12 | -182.789 | 0.1 | air |  |
| 13 | 99.405 | 8.7 | 1.497 / 81.6 | element 7 |
| 14 | 535.16 | 1.8 | air |  |
| 15 | -880.52 | 3.5 | 1.71736 / 29.5 | element 8 |
| 16 | 473.064 | d16 | air |  |
| 17 | 8446.199 | 5.5 | 1.80518 / 25.4 | element 9 |
| 18 | -65.876 | 2 | 1.6968 / 55.5 | element 10 |
| 19 | 78.034 | 4.8 | air |  |
| 20 | -73.708 | 2 | 1.713 / 53.8 | element 11 |
| 21 | 651.228 | d21 | air |  |
| 22 | 220.244 | 9.6 | 1.48749 / 70.2 | element 12 |
| 23 | -50.803 | 2.3 | 1.68893 / 31.1 | element 13 |
| 24 | -97.478 | d24 | air |  |
| 25 | 70.505 | 2.8 | 1.62004 / 36.3 | element 14 |
| 26 | 56.971 | 6.2 | 1.51633 / 64.1 | element 15 |
| 27 | 219.459 | 94.31 | air |  |
| 28 | 286.021 | 3.8 | 1.69895 / 30.1 | element 16 |
| 29 | -205.467 | 12 | air |  |
| 30 | -50.341 | 1.8 | 1.79952 / 42.2 | element 17 |
| 31 | 274.219 | 0.98 | air |  |
| 32 | 100.666 | 5.9 | 1.56883 / 56.3 | element 18 |
| 33 | -99.099 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 87.01 | mm | 0.348 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 600 | mm | 2.4 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 87.01 | mm | 0.348 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
