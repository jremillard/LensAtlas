# Telephoto lens, 6 elements, 105 mm, f/2

- lens: US4908639A/embodiment-1
- source: US4908639A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity and finite
- focal_length_mm: 105
- f_number: 2
- half_field_deg: 11.5
- magnification: -0.0333
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system having a variable out-of-focus
state". It has 6 elements with spherical surfaces only. The focal length is 105 mm at f/2, with a
half field of 11.5 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d6 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 105 | 2 | 11.5 | infinity | 0 | 5 | 30 | 52.774316 |
| 2 | not given | not given | not given | 3100.497 | -0.0333 | 5 | 25.2089 | 57.565286 |
| 3 | not given | not given | not given | 3100.497 | -0.0333 | 5.2 | 25.3702 | 57.204029 |
| 4 | not given | not given | not given | 3100.497 | -0.0333 | 4.9 | 25.1293 | 57.744924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48 | 10 | 1.670249 / 57.53 | element 1 |
| 2 | 446.083 | d2 | air |  |
| 3 | 38.635 | 7.5 | 1.6935 / 53.72 | element 2 |
| 4 | 66.09 | 2.5 | air |  |
| 5 | 255.958 | 3 | 1.68893 / 31.08 | element 3 |
| 6 | 26.161 | d6 | air |  |
| 7 | -31.507 | 3 | 1.71736 / 29.46 | element 4 |
| 8 | -111.66 | 4 | air |  |
| 9 | -94.587 | 4.8 | 1.76684 / 46.8 | element 5 |
| 10 | -40.03 | 0.2 | air |  |
| 11 | 112.887 | 4.8 | 1.796681 / 45.37 | element 6 |
| 12 | -157.361 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.7752 | mm | 0.211 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.0333 |  | 0.000333 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 57.5663 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -0.0333 |  | 0.000333 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 57.205 | mm | 0.229 | printed | lens table of Embodiment 1 in text.md |
| m_4 | magnification, object at the given distance | position 4 | -0.0333 |  | 0.000333 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | image distance from the last surface of the table | position 4 | 57.7459 | mm | 0.231 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Positions 2 to 4 are the same near object. The spacing of the first two groups (d2) differs a
  little: this is how the lens is adjusted to change the spherical aberration.
- Stop: the text says that the stop lies between the front and the rear group, in the space behind
  surface 6. No distance is printed.
