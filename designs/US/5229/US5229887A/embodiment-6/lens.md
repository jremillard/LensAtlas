# Zoom lens, 9 elements, 36 to 102.001 mm, f/3.7 to 10.1

- lens: US5229887A/embodiment-6
- source: US5229887A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.001
- f_number: 3.7 to 10.1
- half_field_deg: 30.15 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 102.001 mm at f/3.7 to 10.1, with a half field of
30.15 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 3.7 | 30.15 | 14.113 | 4.783673 |
| 2 | 55 | not given | not given | 7.396 | 21.745835 |
| 3 | 102.001 | 10.1 | 12 | 1.532 | 63.696701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.173 | 2.25 | 1.60342 / 38.1 | element 1 |
| 2 | 33.431 | 2.8 | air |  |
| 3 | -23.168 | 3.9 | 1.84042 / 43.3 | element 2 |
| 4 | -3790.358 | 0.2 | air |  |
| 5 | 26.015 | 2.3 | 1.79631 / 40.9 | element 3 |
| 6 | 12.01 | 8.1 | 1.53996 / 59.7 | element 4 |
| 7 | -27.661 | 0.2 | air |  |
| 8 | 31.305 | 1.75 | 1.5168 / 64.1 | element 5 |
| 9 | 165.837 | 0.97 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 206.138 | 1.2 | 1.5186 / 70.1 | element 6 |
| 12 | -37.741 | d12 | air |  |
| 13 | -32.51 | 2.3 | 1.80454 / 39.6 | element 7 |
| 14 | -20.189 | 2.3 | air |  |
| 15 | -28.627 | 1.2 | 1.78797 / 47.5 | element 8 |
| 16 | -354.033 | 5.6 | air |  |
| 17 | -12.899 | 1.2 | 1.62041 / 60.3 | element 9 |
| 18 | -35.195 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.785 | mm | 0.0191 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.5 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.749 | mm | 0.087 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102.001 | mm | 0.408 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.714 | mm | 0.255 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
