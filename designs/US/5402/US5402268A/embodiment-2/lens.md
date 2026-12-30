# Telephoto lens, 13 elements, 200 mm, f/4

- lens: US5402268A/embodiment-2
- source: US5402268A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.17
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens system allowing short-distance
photographing operation". It has 13 elements with spherical surfaces only. The focal length is 200
mm at f/4, with a half field of 6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d8 | d14 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 4 | 6.17 | infinity | 0 | 0.997 | 5.9902 | 39.633 | 70.531339 |
| 2 | not given | not given | not given | 483.5721 | -0.5 | 6.7871 | 20.4654 | 25.1578 | 70.528705 |
| 3 | not given | not given | not given | 278.4238 | -1 | 0.997 | 40.6025 | 5.0208 | 70.525385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.515 | 2.5 | 1.80384 / 33.9 | element 1 |
| 2 | 95.411 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -215.817 | 0.3 | air |  |
| 4 | 72.028 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 515.631 | d5 | air |  |
| 6 | 82.825 | 2.5 | 1.86994 / 39.8 | element 4 |
| 7 | 39.674 | 8 | 1.6968 / 55.6 | element 5 |
| 8 | 229.416 | d8 | air |  |
| 9 | 118.583 | 2 | 1.6172 / 54 | element 6 |
| 10 | 29.047 | 5 | 1.80384 / 33.9 | element 7 |
| 11 | 57.872 | 4 | air |  |
| 12 | -123.385 | 4 | 1.80384 / 33.9 | element 8 |
| 13 | -62.418 | 3 | 1.64 / 60 | element 9 |
| 14 | 46.398 | d14 | air |  |
| 15 | -17676.956 | 2 | 1.6727 / 32.2 | element 10 |
| 16 | 87.569 | 6 | 1.603 / 65.4 | element 11 |
| 17 | -56.202 | 41.5 | air |  |
| 18 | -61.913 | 2.5 | 1.7481 / 52.3 | element 12 |
| 19 | 7559.136 | 0.4 | air |  |
| 20 | 111.209 | 6 | 1.53172 / 49 | element 13 |
| 21 | -121.521 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 70.5371 | mm | 0.282 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 70.5371 | mm | 0.282 | printed | lens table of Embodiment 2 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 70.5371 | mm | 0.282 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Positions 2 and 3 are near settings. Object distances, spaces and image distances are printed.
