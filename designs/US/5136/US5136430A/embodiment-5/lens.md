# Zoom lens, 18 elements, 200 to 600 mm, f/5.6

- lens: US5136430A/embodiment-5
- source: US5136430A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200 to 600
- f_number: 5.6
- half_field_deg: 6.2 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Inner focusing type telephoto zoom lens". It has
18 elements with spherical surfaces only. The focal length is 200 to 600 mm at f/5.6, with a half
field of 6.2 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 27. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d16 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 0.25 | 72.139 | 34.246 | 119.863397 |
| 2 | 400 | 5.6 | not given | 38.473 | 36.625 | 31.537 | 119.866365 |
| 3 | 600 | 5.6 | 2 | 50.858 | 2.29 | 53.487 | 119.865838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 321.821 | 12 | 1.49782 / 82.6 | element 1 |
| 2 | -729.411 | 0.2 | air |  |
| 3 | 136.902 | 5.8 | 1.75692 / 31.7 | element 2 |
| 4 | 93.5 | 19 | 1.49782 / 82.6 | element 3 |
| 5 | 441.164 | 63.989 | air |  |
| 6 | -2227.832 | 3.9 | 1.713 / 54 | element 4 |
| 7 | 173.14 | 5.7 | air |  |
| 8 | -455.08 | 3.9 | 1.74443 / 49.5 | element 5 |
| 9 | 157.808 | 1.7 | air |  |
| 10 | 168.319 | 7.6 | 1.68893 / 31.1 | element 6 |
| 11 | -626.652 | 25.782 | air |  |
| 12 | 211.907 | 5.2 | 1.62041 / 60.3 | element 7 |
| 13 | -736.731 | 0.2 | air |  |
| 14 | 196.394 | 3.2 | 1.7552 / 27.6 | element 8 |
| 15 | 124 | 7.2 | 1.49782 / 82.6 | element 9 |
| 16 | -600.71 | d16 | air |  |
| 17 | 7570.71 | 2 | 1.6516 / 58.5 | element 10 |
| 18 | 68.03 | 5.5 | air |  |
| 19 | -76.369 | 2.3 | 1.713 / 54 | element 11 |
| 20 | 65.631 | 4 | 1.86074 / 23 | element 12 |
| 21 | 409.227 | d21 | air |  |
| 22 | 176.858 | 6.9 | 1.6228 / 57 | element 13 |
| 23 | -48 | 2.3 | 1.75692 / 31.7 | element 14 |
| 24 | -131.074 | d24 | air |  |
| 25 | 72.169 | 5 | 1.49782 / 82.6 | element 15 |
| 26 | 142.978 | 49 | air |  |
| 27 | 123.125 | 5.1 | 1.54739 / 53.6 | element 16 |
| 28 | -116 | 16.3 | air |  |
| 29 | -60 | 2 | 1.79668 / 45.4 | element 17 |
| 30 | 109.778 | 6 | 1.51835 / 60.3 | element 18 |
| 31 | -108.343 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 119.861 | mm | 0.479 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 119.861 | mm | 0.479 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 119.861 | mm | 0.479 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies in the sixth lens group, close to the image. It does not
  say at what distance, so surface 27 next to it is used.
