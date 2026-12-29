# Zoom lens, 10 elements, 46.3 to 72.8 mm, f/4.09 to 5.5

- lens: US5801887A/embodiment-1
- source: US5801887A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.3 to 72.8
- f_number: 4.09 to 5.5
- half_field_deg: 37.53 to 25.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 46.3 to 72.8 mm at f/4.09 to 5.5, with a half
field of 37.53 to 25.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d22 |
|---|---|---|---|---|---|
| 1 | 46.3 | 4.09 | 37.53 | 19.70929 | 17.75357 |
| 2 | 60 | not given | not given | 8.6012 | 26.325266 |
| 3 | 72.8 | 5.5 | 25.38 | 2.00066 | 34.333866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.6938 | 2 | 1.796681 / 45.37 | element 1 |
| 2 | 27.4491 | 9 | air |  |
| 3 | 763.5595 | 2 | 1.772789 / 49.45 | element 2 |
| 4 | 87.489 | 1.95 | air |  |
| 5 | 43.7638 | 4.5 | 1.804581 / 25.5 | element 3 |
| 6 | 147.3041 | d6 | air |  |
| 7 | 94.9146 | 3.3 | 1.61272 / 58.54 | element 4 |
| 8 | -47.9371 | 0.1 | air |  |
| 9 | 33.9272 | 4.1 | 1.58913 / 61.09 | element 5 |
| 10 | 3625.2475 | 1.3 | air |  |
| 11 | -41.7168 | 2.5 | 1.79504 / 28.56 | element 6 |
| 12 | 95.4478 | 1.4 | air |  |
| 13 | -51.9798 | 2.5 | 1.5168 / 64.1 | element 7 |
| 14 | -27.7921 | 4 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | infinity | 8 | air |  |
| 17 | -546.7999 | 4 | 1.5168 / 64.1 | element 8 |
| 18 | -44.463 | 26.4 | air |  |
| 19 | -20.4727 | 2 | 1.796681 / 45.37 | element 9 |
| 20 | -42.1461 | 0.1 | air |  |
| 21 | -1444.5685 | 3.8 | 1.772789 / 49.45 | element 10 |
| 22 | -160.14 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3 | mm | 0.185 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.7537 | mm | 0.071 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.32545 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.3341 | mm | 0.137 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
