# Camera lens, 9 elements, 51.6 mm

- lens: US5257137A/embodiment-2
- source: US5257137A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 51.6
- f_number: not given
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Photo-taking lens for an underwater camera". It
has 9 elements with spherical surfaces only. The focal length is 51.6 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table. It is in a medium 1.33306 / 53.98, water.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | not given | not given | infinity | 0 | 42.6244 | 2.3912 | 45.810639 |
| 2 | not given | not given | not given | 112.0831 | -0.5 | 23.2434 | 21.7722 | 45.809823 |
| 3 | not given | not given | not given | 69.1333 | -1 | 3.8624 | 41.1532 | 45.807887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.5168 / 64.1 |  |
| 2 | infinity | d2 | air |  |
| 3 | 43.499 | 3 | 1.76684 / 46.8 | element 1 |
| 4 | 18.717 | 9 | air |  |
| 5 | 33.011 | 3 | 1.75692 / 31.6 | element 2 |
| 6 | 98.598 | 0.1 | air |  |
| 7 | 30.127 | 4.5 | 1.79668 / 45.4 | element 3 |
| 8 | -300 | 2 | 1.64831 / 33.7 | element 4 |
| 9 | 27.511 | 9.49 | air |  |
| 10 | -47.134 | 3 | 1.80518 / 25.4 | element 5 |
| 11 | 39.212 | 1.2 | air |  |
| 12 | 54.978 | 7 | 1.79668 / 45.4 | element 6 |
| 13 | -28.357 | 0.1 | air |  |
| 14 | 74.48 | 3.5 | 1.77279 / 49.4 | element 7 |
| 15 | 416.366 | d15 | air |  |
| 16 | 120 | 5.5 | 1.60342 / 38 | element 8 |
| 17 | -39.037 | 2 | air |  |
| 18 | -36.689 | 2 | 1.79668 / 45.4 | element 9 |
| 19 | 171.93 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.8116 | mm | 0.183 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 45.8116 | mm | 0.183 | printed | lens table of Embodiment 2 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 45.8116 | mm | 0.183 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is for use under water. Object distances, spaces and image distances of the near settings
  are printed. The object distances are in water: only so do the magnifications and image distances
  follow.
- Water: the text prints the index 1.3306. The printed distances and magnifications give 1.3331, so
  1.33306, the usual value, is used and 1.3306 is taken as a misprint.
- Aperture: the text says that the F-number is about 2.8 for this embodiment.
