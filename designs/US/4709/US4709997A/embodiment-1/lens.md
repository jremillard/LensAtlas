# Zoom lens, 11 elements, 98.4 to 235.7 mm, f/8

- lens: US4709997A/embodiment-1
- source: US4709997A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 98.4 to 235.7
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.143 to -0.5

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 98.4 to 235.7 mm at f/8, at a magnification of -0.143 to -0.5.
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d12 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 98.4 | 8 | not given | 667.904536 | -0.143 | 2.99 | 61.97 | 174.699427 |
| 2 | not given | 8 | not given | 647.021721 | -0.22 | 22.99 | 41.97 | 196.650813 |
| 3 | not given | 8 | not given | 623.701881 | -0.33 | 39.99 | 24.97 | 218.384505 |
| 4 | 235.7 | 8 | not given | 609.355043 | -0.5 | 58.49 | 6.47 | 233.577345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.19 | 2.63 | 1.71736 / 29.5 | element 1 |
| 2 | 82.533 | 12.74 | 1.49782 / 82.3 | element 2 |
| 3 | -483.867 | 0.1 | air |  |
| 4 | 76.769 | 7 | 1.49782 / 82.3 | element 3 |
| 5 | 203.09 | d5 | air |  |
| 6 | 619.932 | 1.42 | 1.59319 / 67.9 | element 4 |
| 7 | 25.832 | 7.08 | air |  |
| 8 | -311.324 | 3.62 | 1.71736 / 29.5 | element 5 |
| 9 | -86.3 | 1.62 | 1.59319 / 67.9 | element 6 |
| 10 | 50.842 | 1.41 | air |  |
| 11 | 37.18 | 4.32 | 1.717 / 48.1 | element 7 |
| 12 | 144.368 | d12 | air |  |
| 13 | 41.012 | 6.41 | 1.49782 / 82.3 | element 8 |
| 14 | 178.844 | 7.78 | air |  |
| 15 | 420.448 | 5.43 | 1.51454 / 54.6 | element 9 |
| 16 | 53.028 | 7.61 | air |  |
| 17 | 112.927 | 8.16 | 1.5168 / 64.1 | element 10 |
| 18 | -22.84 | 1.53 | 1.66755 / 42 | element 11 |
| 19 | -52.642 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 98.4 | mm | 0.394 | printed | lens table of Embodiment 1 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.143 |  | 0.00143 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.22 |  | 0.005 | printed | lens table of Embodiment 1 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.33 |  | 0.005 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 235.7 | mm | 0.943 | printed | lens table of Embodiment 1 in text.md |
| m_4 | magnification, absolute value, object at the given distance | position 4 | 0.5 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The distance to the image of the near object, Bf: 174.73, 196.74, 218.34, 233.63.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens group, nearer to the third.
- The patent does not print the object distances. They are calculated from the printed
  magnifications.
