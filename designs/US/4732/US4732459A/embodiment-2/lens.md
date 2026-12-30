# Camera lens, 11 elements, 300 mm, f/2

- lens: US4732459A/embodiment-2
- source: US4732459A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 300
- f_number: 2
- half_field_deg: not given
- magnification: -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements with
spherical surfaces only. The focal length is 300 mm at f/2. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 300 | 2 | not given | infinity | 0 | 78.913 | 23.602 | 110.036812 |
| 2 | not given | not given | not given | 3224.39682 | -0.1 | 95.713 | 6.802 | 110.166774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 396.963 | 15 | 1.62041 / 60.3 | element 1 |
| 2 | -856.209 | 0.4 | air |  |
| 3 | 169.663 | 25 | 1.49782 / 82.3 | element 2 |
| 4 | -848.7 | 2.35 | air |  |
| 5 | -708 | 5 | 1.75692 / 31.7 | element 3 |
| 6 | 295.194 | 1.4 | air |  |
| 7 | 171.269 | 16 | 1.49782 / 82.3 | element 4 |
| 8 | 686.191 | d8 | air |  |
| 9 | 1756.745 | 10 | 1.79504 / 28.6 | element 5 |
| 10 | -140.24 | 3 | 1.51454 / 54.6 | element 6 |
| 11 | 138.77 | 9.626 | air |  |
| 12 | -165.595 | 3.95 | 1.58913 / 61.2 | element 7 |
| 13 | 87.786 | d13 | air |  |
| 14 | 628.332 | 1.5 | 1.68893 / 31.1 | element 8 |
| 15 | 130 | 7 | 1.6935 / 53.8 | element 9 |
| 16 | -727.144 | 2 | air |  |
| 17 | 254.899 | 2.35 | 1.69895 / 30.1 | element 10 |
| 18 | 127 | 8.5 | 1.6968 / 55.6 | element 11 |
| 19 | -169.604 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 300.0 | mm | 1.2 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 110.073 | mm | 0.44 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting: the text says that the second group moves 16.8 toward the
  image, for a magnification of -0.1. The near object distance is not printed. It is calculated from
  the printed magnification.
