# Zoom lens, 13 elements, 71.4 to 292 mm, f/4.09 to 5.53

- lens: US5838499A/table-1
- source: US5838499A
- example: Table 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 71.4 to 292
- f_number: 4.09 to 5.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 71.4 to 292 mm at f/4.09 to 5.53. The table gives
5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d9 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.09 | 2.24712 | 4.05926 | 51.36844 | 24.71155 | 40.27826 |
| 2 | 92 | not given | 10.61626 | 8.39595 | 40.91408 | 22.46008 | 49.45647 |
| 3 | 150 | not given | 30.07192 | 14.10191 | 19.66089 | 18.55166 | 64.46699 |
| 4 | 247.09 | not given | 58.6875 | 12.54309 | 3.07721 | 8.07856 | 82.19061 |
| 5 | 292 | 5.53 | 70.04645 | 6.8104 | 3.68437 | 1.84516 | 95.48094 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.749 | 2.2 | 1.80384 / 33.89 | element 1 |
| 2 | 92.0937 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -550.3617 | 0.4 | air |  |
| 4 | 91.6817 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -18681.327 | d5 | air |  |
| 6 | -160.9857 | 1.7 | 1.79631 / 40.9 | element 4 |
| 7 | 46.9216 | 2 | air |  |
| 8 | 36.7135 | 4.6 | 1.71736 / 29.46 | element 5 |
| 9 | 172.5753 | d9 | air |  |
| 10 | -59.4804 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 52.9553 | 1.6 | air |  |
| 12 | 70.5629 | 4.4 | 1.71736 / 29.46 | element 7 |
| 13 | -96.559 | d13 | air |  |
| 14 | 75.0532 | 2 | 1.804581 / 25.5 | element 8 |
| 15 | 41.7904 | 6.2 | 1.51835 / 60.23 | element 9 |
| 16 | -69.582 | 0.2 | air |  |
| 17 | 51.0132 | 6 | 1.56384 / 60.69 | element 10 |
| 18 | -46.4295 | 1.5 | 1.80384 / 33.89 | element 11 |
| 19 | -162.7886 | d19 | air |  |
| 20 | 206.6818 | 3 | 1.69911 / 27.83 | element 12 |
| 21 | -74.4635 | 3.8 | air |  |
| 22 | -69.0975 | 1.5 | 1.772789 / 49.45 | element 13 |
| 23 | 32.9492 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.27826 | mm | 0.4284 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 92 | mm | 0.368 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.45647 | mm | 0.552 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.46699 | mm | 0.9 | printed | Table 1 in text.md |
| f_4 | focal length | position 4 | 247.09 | mm | 0.988 | printed | Table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 82.19061 | mm | 1.48254 | printed | Table 1 in text.md |
| f_5 | focal length | position 5 | 292 | mm | 1.17 | printed | Table 1 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 95.48094 | mm | 1.752 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the five groups are 147.118, -169.999, -103.559, 46.220 and -50.000, as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
