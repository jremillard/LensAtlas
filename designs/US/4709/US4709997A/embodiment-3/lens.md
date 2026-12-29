# Zoom lens, 10 elements, 98.7 to 233.4 mm, f/8

- lens: US4709997A/embodiment-3
- source: US4709997A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 98.7 to 233.4
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.143 to -0.5

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 98.7 to 233.4 mm at f/8, at a magnification of -0.143 to -0.5.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d12 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 98.7 | 8 | not given | 671.463256 | -0.143 | 2.56 | 59.22 | 170.511843 |
| 2 | not given | 8 | not given | 650.824263 | -0.219 | 22.06 | 39.72 | 192.256925 |
| 3 | not given | 8 | not given | 628.225444 | -0.33 | 39.06 | 22.72 | 214.480447 |
| 4 | 233.4 | 8 | not given | 611.887901 | -0.5 | 57.06 | 4.72 | 230.835337 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.161 | 2.63 | 1.71736 / 29.5 | element 1 |
| 2 | 81.871 | 12.74 | 1.49782 / 82.3 | element 2 |
| 3 | -438.104 | 0.1 | air |  |
| 4 | 72.32 | 7 | 1.49782 / 82.3 | element 3 |
| 5 | 171.932 | d5 | air |  |
| 6 | 608.486 | 1.41 | 1.59319 / 67.9 | element 4 |
| 7 | 26.822 | 7.05 | air |  |
| 8 | -1192.859 | 4.53 | 1.71736 / 29.5 | element 5 |
| 9 | -98.582 | 1.61 | 1.59319 / 67.9 | element 6 |
| 10 | 51.421 | 2.01 | air |  |
| 11 | 37.428 | 5.23 | 1.717 / 48.1 | element 7 |
| 12 | 99.739 | d12 | air |  |
| 13 | 42.298 | 21.26 | 1.49782 / 82.3 | element 8 |
| 14 | 49.126 | 8.6 | air |  |
| 15 | 124.928 | 8 | 1.51454 / 54.6 | element 9 |
| 16 | -23.509 | 2 | 1.6727 / 32.2 | element 10 |
| 17 | -53.188 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 98.7 | mm | 0.395 | printed | lens table of Embodiment 3 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.143 |  | 0.00143 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.219 |  | 0.00219 | printed | lens table of Embodiment 3 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.33 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 233.4 | mm | 0.934 | printed | lens table of Embodiment 3 in text.md |
| m_4 | magnification, absolute value, object at the given distance | position 4 | 0.5 |  | 0.05 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The distance to the image of the near object, Bf: 170.49, 197.27, 214.48, 230.87.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens group, nearer to the third.
- The patent does not print the object distances. They are calculated from the printed
  magnifications.
