# Zoom lens, 20 elements, 82.5 to 196 mm, f/2.87 to 2.88

- lens: US5477297A/embodiment-1
- source: US5477297A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82.5 to 196
- f_number: 2.87 to 2.88
- half_field_deg: 14.9 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reducing
function". It has 20 elements with spherical surfaces only. The focal length is 82.5 to 196 mm at
f/2.87 to 2.88, with a half field of 14.9 to 6.07 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d17 | d22 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 82.5 | 2.87 | 14.9 | 1.89479 | 23.9119 | 15.92573 | 45.95075 |
| 2 | 196 | 2.88 | 6.07 | 36.06282 | 2.5425 | 3.1271 | 45.95063 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.7728 | 3 | 1.86074 / 23.01 | element 1 |
| 2 | 81.9056 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | -1122.489 | 0.5 | air |  |
| 4 | 147.0487 | 5 | 1.49782 / 82.52 | element 3 |
| 5 | 1289.3781 | 0.5 | air |  |
| 6 | 139.6213 | 4 | 1.49782 / 82.52 | element 4 |
| 7 | 308.5193 | d7 | air |  |
| 8 | -2307.0854 | 3 | 1.86074 / 23.01 | element 5 |
| 9 | -140.1693 | 2.4 | 1.84042 / 43.35 | element 6 |
| 10 | 185.0435 | 1.25 | air |  |
| 11 | 5934.348 | 1.5 | 1.6172 / 54.01 | element 7 |
| 12 | 77.4974 | 17.0767 | air |  |
| 13 | -112.4835 | 1.5 | 1.5186 / 69.98 | element 8 |
| 14 | 41.0222 | 4.7 | 1.80458 / 25.5 | element 9 |
| 15 | 140.1085 | 2.9 | air |  |
| 16 | -113.1904 | 1.5 | 1.717 / 48.04 | element 10 |
| 17 | 125.8795 | d17 | air |  |
| 18 | 313.7972 | 4.8 | 1.51835 / 60.23 | element 11 |
| 19 | -80.4956 | 0.2 | air |  |
| 20 | 123.7231 | 7.8 | 1.56384 / 60.69 | element 12 |
| 21 | -49.838 | 1.6 | 1.75692 / 31.62 | element 13 |
| 22 | -228.8136 | d22 | air |  |
| 23 | 287.3354 | 4 | 1.49782 / 82.52 | element 14 |
| 24 | -187.8453 | 1.6 | air |  |
| 25 | -78.3727 | 2.5 | 1.84666 / 23.82 | element 15 |
| 26 | -86.2338 | 1.3128 | air |  |
| 27 | 44.7702 | 5.9358 | 1.49782 / 82.52 | element 16 |
| 28 | 104.2686 | 2.2429 | air |  |
| 29 | infinity | 0.2 | air | stop |
| 30 | 29.6647 | 4.5096 | 1.50137 / 56.41 | element 17 |
| 31 | 49.5802 | 0.5701 | air |  |
| 32 | 55.4366 | 3.5138 | 1.80384 / 33.89 | element 18 |
| 33 | 27.7231 | 20.4617 | air |  |
| 34 | 173.6793 | 7.8581 | 1.60342 / 38.03 | element 19 |
| 35 | -104.7584 | 14.6083 | air |  |
| 36 | -35.2421 | 3.1161 | 1.78797 / 47.47 | element 20 |
| 37 | -55.9019 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.951 | mm | 0.184 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.951 | mm | 0.184 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
