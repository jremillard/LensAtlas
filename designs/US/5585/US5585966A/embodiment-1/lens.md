# Zoom lens, 13 elements, 72.17 to 290.05 mm, f/4.17 to 5.66

- lens: US5585966A/embodiment-1
- source: US5585966A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 72.17 to 290.05
- f_number: 4.17 to 5.66
- half_field_deg: 17.08 to 4.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with vibration reduction function". It
has 13 elements with spherical surfaces only. The focal length is 72.17 to 290.05 mm at f/4.17 to
5.66, with a half field of 17.08 to 4.19 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 72.17 | 4.17 | 17.08 | 3.34305 | 29.81407 | 30.25171 | 53.016093 |
| 2 | 290.05 | 5.66 | 4.19 | 58.70305 | 3.00407 | 1.69171 | 81.595424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.3059 | 4.9 | 1.48749 / 70.41 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 110.7182 | 7.93 | 1.49782 / 82.52 | element 2 |
| 4 | -152.3206 | 0.98 | air |  |
| 5 | -164.7363 | 2.5 | 1.80518 / 25.35 | element 3 |
| 6 | -1185.619 | d6 | air |  |
| 7 | 530.3661 | 4.83 | 1.80518 / 25.35 | element 4 |
| 8 | -35.4781 | 1.5 | 1.6968 / 55.6 | element 5 |
| 9 | 49.9005 | 3.45 | air |  |
| 10 | -43.1901 | 2.66 | 1.71736 / 29.46 | element 6 |
| 11 | -30.1353 | 1.5 | 1.7725 / 49.68 | element 7 |
| 12 | 212.1666 | d12 | air |  |
| 13 | 94.3757 | 6.97 | 1.58913 / 61.09 | element 8 |
| 14 | -27.0236 | 1.5 | 1.80518 / 25.35 | element 9 |
| 15 | -55.2273 | d15 | air |  |
| 16 | 30.401 | 4.93 | 1.49782 / 82.52 | element 10 |
| 17 | 166.5003 | 26.61 | air |  |
| 18 | 47.7833 | 4.3 | 1.59507 / 35.51 | element 11 |
| 19 | -99.092 | 1.89 | air |  |
| 20 | -31.882 | 1.5 | 1.834 / 37.2 | element 12 |
| 21 | 31.8903 | 1.86 | air |  |
| 22 | 36.24 | 5.25 | 1.6727 / 32.17 | element 13 |
| 23 | -261.8493 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.17 | mm | 0.289 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.0155 | mm | 0.212 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 290.05 | mm | 1.16 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 81.5938 | mm | 0.326 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the second and the third lens group, near the third. It does not say at
  what distance, so surface 13 next to it is used.
