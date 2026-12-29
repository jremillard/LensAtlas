# Zoom lens, 14 elements, 100 to 299.4 mm

- lens: US5579171A/embodiment-1
- source: US5579171A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 299.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens equipped with the image stabilizing
function". It has 14 elements with spherical surfaces only. The focal length is 100 to 299.4 mm. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | not given | not given | 2.79132 | 41.4728 | 21.8264 | 56.511428 |
| 2 | 299.4 | not given | not given | 55.3838 | 2.2453 | 8.4614 | 56.511444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.2 | 8.8 | 1.49782 / 82.52 | element 1 |
| 2 | -4776.2252 | 15.8929 | air |  |
| 3 | 84.9 | 3.2 | 1.79631 / 40.9 | element 2 |
| 4 | 55.8 | 12.4 | 1.49782 / 82.52 | element 3 |
| 5 | 832.6739 | 2.5971 | air |  |
| 6 | 3300 | 3.3 | 1.749501 / 35.19 | element 4 |
| 7 | 280.6838 | d7 | air |  |
| 8 | -515 | 3.5 | 1.74 / 28.19 | element 5 |
| 9 | -73.85 | 2 | 1.772789 / 49.45 | element 6 |
| 10 | 59 | 6 | air |  |
| 11 | -63 | 2 | 1.713 / 53.93 | element 7 |
| 12 | 58.6 | 3.5 | 1.804581 / 25.5 | element 8 |
| 13 | -3068.9296 | d13 | air |  |
| 14 | 131.5 | 6 | 1.531721 / 48.97 | element 9 |
| 15 | -36.4 | 2 | 1.804581 / 25.5 | element 10 |
| 16 | -64.5181 | d16 | air |  |
| 17 | infinity | 1 | air |  |
| 18 | 45.42 | 5.5 | 1.49782 | element 11 |
| 19 | -103.422 | 6.2 | air |  |
| 20 | -83.95 | 3 | 1.68893 / 31.08 | element 12 |
| 21 | -3732.2486 | 5 | air |  |
| 22 | infinity | 37 | air |  |
| 23 | 195 | 3.5 | 1.71736 / 29.46 | element 13 |
| 24 | -141.2622 | 3 | air |  |
| 25 | -35.15 | 3 | 1.651599 / 58.5 | element 14 |
| 26 | -110.5743 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.5115 | mm | 0.226 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 299.4 | mm | 1.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.5115 | mm | 0.226 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it near the object side of the fourth lens unit; surfaces 17 and 22 are plane
  stops, one of them fixed. It does not say at what distance, so surface 17 next to it is used.
