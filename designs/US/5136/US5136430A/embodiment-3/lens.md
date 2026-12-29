# Zoom lens, 18 elements, 200 to 600 mm, f/5.6

- lens: US5136430A/embodiment-3
- source: US5136430A
- example: Embodiment 3, in text.md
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

| position | focal length | F-number | half field (deg) | d11 | d16 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 22.093 | 0.324 | 74.459 | 9.465 | 119.647026 |
| 2 | 400 | 5.6 | not given | 23.093 | 37.128 | 39.072 | 8.048 | 119.639639 |
| 3 | 600 | 5.6 | 2 | 23.093 | 49.173 | 4.518 | 30.556 | 119.639479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250.282 | 13.5 | 1.49782 / 82.6 | element 1 |
| 2 | -665.781 | 0.4 | air |  |
| 3 | 112.729 | 5.5 | 1.75692 / 31.7 | element 2 |
| 4 | 77.5 | 20 | 1.49782 / 82.6 | element 3 |
| 5 | 306.318 | 54.725 | air |  |
| 6 | -1239.253 | 3.1 | 1.713 / 54 | element 4 |
| 7 | 126.042 | 5.9 | air |  |
| 8 | -560.767 | 3.1 | 1.74443 / 49.5 | element 5 |
| 9 | 137.077 | 1.35 | air |  |
| 10 | 129.944 | 6.5 | 1.68893 / 31.1 | element 6 |
| 11 | -1115.385 | d11 | air |  |
| 12 | 243.331 | 5 | 1.62041 / 60.3 | element 7 |
| 13 | -713.457 | 0.2 | air |  |
| 14 | 182.229 | 3.1 | 1.7495 / 35.2 | element 8 |
| 15 | 104 | 7.7 | 1.5186 / 70.1 | element 9 |
| 16 | -405.171 | d16 | air |  |
| 17 | 7425.119 | 2.1 | 1.64 / 60 | element 10 |
| 18 | 69.01 | 4.95 | air |  |
| 19 | -76.181 | 2.1 | 1.713 / 54 | element 11 |
| 20 | 64 | 4 | 1.86074 / 23 | element 12 |
| 21 | 306.154 | d21 | air |  |
| 22 | 203.3 | 7.2 | 1.62041 / 60.3 | element 13 |
| 23 | -49.5 | 2.4 | 1.75692 / 31.7 | element 14 |
| 24 | -126.094 | d24 | air |  |
| 25 | 68.85 | 4.7 | 1.5186 / 70.1 | element 15 |
| 26 | 132.997 | 53.5 | air |  |
| 27 | 120.513 | 4.8 | 1.54739 / 53.6 | element 16 |
| 28 | -138.869 | 15.1 | air |  |
| 29 | -62.782 | 2.3 | 1.79668 / 45.4 | element 17 |
| 30 | 96.998 | 5 | 1.51454 / 54.6 | element 18 |
| 31 | -88.457 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 119.64 | mm | 0.479 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 119.64 | mm | 0.479 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 119.64 | mm | 0.479 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 22.093 for the space after surface 11 at 200 mm and 23.093 at the other
  positions. This space does not change with zooming in the other examples, so 23.093 is probably
  right at 200 mm too. The table above has the printed number.
- Stop: the patent only says that it lies in the sixth lens group, close to the image. It does not
  say at what distance, so surface 27 next to it is used.
