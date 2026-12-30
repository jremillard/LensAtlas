# Fisheye lens, 8 elements, 15.4 mm, f/2.86

- lens: US5434713A/embodiment-5
- source: US5434713A
- example: Embodiment 5, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 15.4
- f_number: 2.86
- half_field_deg: 90
- magnification: -0.0333
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nikon Corporation from the patent "Fisheye lens having a short distance
compensating function". It has 8 elements with spherical surfaces only. The focal length is 15.4 mm
at f/2.86, with a half field of 90 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.47 behind surface 8, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 15.4 | 2.86 | 90 | infinity | 0 | 0.05 | 37.999449 |
| 2 | not given | not given | not given | 453.6264 | -0.0333 | 0.3253 | 38.510656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.028 | 1.96 | 1.67025 / 57.5 | element 1 |
| 2 | 12.061 | 8 | air |  |
| 3 | 59.825 | 2.95 | 1.73038 / 25.5 | element 2 |
| 4 | 300.32 | 0.98 | air |  |
| 5 | 223.777 | 1.96 | 1.64 / 60 | element 3 |
| 6 | 17.224 | 4.9 | air |  |
| 7 | 62.981 | 9.8 | 1.72825 / 28.3 | element 4 |
| 8 | -171.273 | 2.94 | air |  |
| 9 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.78 | air |  |
| 11 | 20.191 | 3.9 | 1.4645 / 65.8 | element 5 |
| 12 | 21.788 | 1.65 | air |  |
| 13 | -76.172 | 2.8 | 1.4645 / 65.8 | element 6 |
| 14 | -17.891 | d14 | air |  |
| 15 | 42.043 | 7.36 | 1.48749 / 70.4 | element 7 |
| 16 | -13.281 | 1 | 1.86074 / 23 | element 8 |
| 17 | -21.946 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4 | mm | 0.0616 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9996 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.0333 |  | 0.000333 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 38.5108 | mm | 0.154 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop lies between the fourth lens and the filter, without a distance.
