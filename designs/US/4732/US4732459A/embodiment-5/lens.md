# Camera lens, 11 elements, 400 mm, f/2.8

- lens: US4732459A/embodiment-5
- source: US4732459A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 400
- f_number: 2.8
- half_field_deg: not given
- magnification: -0.116
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements with
spherical surfaces only. The focal length is 400 mm at f/2.8. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d13 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 400 | 2.8 | not given | infinity | 0 | 86.847 | 18.449 | 111.614113 |
| 2 | not given | not given | not given | 3653.7418 | -0.116 | 100.347 | 4.949 | 111.258299 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 366.543 | 15 | 1.49782 / 82.3 | element 1 |
| 2 | -644.512 | 0 | air |  |
| 3 | 213.552 | 21 | 1.49782 / 82.3 | element 2 |
| 4 | -441.81 | 5 | air |  |
| 5 | -394.853 | 4.8 | 1.7495 / 35.2 | element 3 |
| 6 | 432.18 | 1.3 | air |  |
| 7 | 156.381 | 14 | 1.49782 / 82.3 | element 4 |
| 8 | 1095.641 | d8 | air |  |
| 9 | -46400 | 7 | 1.7847 / 26.1 | element 5 |
| 10 | -139.436 | 2.5 | 1.6516 / 58.5 | element 6 |
| 11 | 128.33 | 10 | air |  |
| 12 | -172.383 | 3.5 | 1.5168 / 64.1 | element 7 |
| 13 | 104.035 | d13 | air |  |
| 14 | 487.163 | 1.5 | 1.67163 / 38.9 | element 8 |
| 15 | 98.542 | 10 | 1.59319 / 67.9 | element 9 |
| 16 | -100.861 | 25.5 | air |  |
| 17 | infinity | 2 | 1.5168 / 64.1 |  |
| 18 | infinity | 7.7 | air |  |
| 19 | -161.289 | 2.8 | 1.78797 / 47.5 | element 10 |
| 20 | -458.625 | 1 | air |  |
| 21 | 609.162 | 5.7 | 1.53172 / 49.1 | element 11 |
| 22 | -191.968 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 400.0 | mm | 1.6 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 111.255 | mm | 0.445 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.116 |  | 0.00116 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting: the text says that the second group moves 13.5 toward the
  image, for a magnification of -0.116. The near object distance is not printed. It is calculated
  from the printed magnification.
