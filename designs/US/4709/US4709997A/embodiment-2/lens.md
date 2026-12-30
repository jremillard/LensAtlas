# Zoom lens, 12 elements, 98 to 231.6 mm, f/8

- lens: US4709997A/embodiment-2
- source: US4709997A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 98 to 231.6
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 98 to 231.6 mm at f/8. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | magnification | object distance | d5 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 98 | -0.143 | 671.688313 | 2.34 | 58.34 | 156.6865 |
| 2 | 141.42 | -0.215 | 651.928765 | 20.84 | 39.84 | 177.6484 |
| 3 | 191.12 | -0.325 | 628.907669 | 37.84 | 22.84 | 200.1754 |
| 4 | 231.6 | -0.5 | 611.2407 | 56.34 | 4.34 | 217.1041 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.824 | 2.6 | 1.72825 / 28.3 | element 1 |
| 2 | 67.312 | 13.5 | 1.49782 / 82.3 | element 2 |
| 3 | 358.439 | 0.1 | air |  |
| 4 | 92.232 | 8.5 | 1.6935 / 53.8 | element 3 |
| 5 | 930.892 | d5 | air |  |
| 6 | 548.706 | 1.6 | 1.59319 / 67.9 | element 4 |
| 7 | 27.06 | 7 | air |  |
| 8 | -440.63 | 4.5 | 1.71736 / 29.5 | element 5 |
| 9 | -87.885 | 1.6 | 1.59319 / 67.9 | element 6 |
| 10 | 49.352 | 2 | air |  |
| 11 | 38.065 | 5.2 | 1.717 / 48.1 | element 7 |
| 12 | 119.535 | d12 | air |  |
| 13 | 64.566 | 3 | 1.49782 / 82.3 | element 8 |
| 14 | infinity | 0.1 | air |  |
| 15 | 36.401 | 7.7 | 1.49782 / 82.3 | element 9 |
| 16 | 55.012 | 11.4 | air |  |
| 17 | 101.943 | 1.5 | 1.79631 / 41 | element 10 |
| 18 | 37.651 | 10.4 | air |  |
| 19 | 65.962 | 8.6 | 1.5168 / 64.1 | element 11 |
| 20 | -29.015 | 5.6 | 1.744 / 45.1 | element 12 |
| 21 | -65.239 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 98 | mm | 0.392 | printed | Embodiment 2 in text.md |
| m_1 | magnification | position 1 | -0.143 |  | 0.000715 | printed | Embodiment 2 in text.md |
| m_2 | magnification | position 2 | -0.215 |  | 0.001075 | printed | Embodiment 2 in text.md |
| m_3 | magnification | position 3 | -0.325 |  | 0.001625 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 231.6 | mm | 0.926 | printed | Embodiment 2 in text.md |
| m_4 | magnification | position 4 | -0.5 |  | 0.0025 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 133 | mm | 0.532 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 6 to 12 |  | -51.909 | mm | 0.2076 | printed | lens table of Embodiment 2 in text.md |
| f_g3 | focal length, surfaces 13 to 21 |  | 89.027 | mm | 0.3561 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 3 is 358.439, the patent
  text has -358.439. With this sign the printed focal length of the first group follows exactly.
- The calculated focal length at position 1 is 98.65, 0.7 % more than the printed one, and that of
  the third group is 89.34 instead of 89.027. So one number of the third group must be slightly
  wrong too. Several changes of one digit would fit (radius of surface 17 or 19, index of element
  8), so the table stays as printed there.
- The object distance is calculated from the printed magnification.
- Stop: the text says that it is between the second and the third lens group, nearer to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
