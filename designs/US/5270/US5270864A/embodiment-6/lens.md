# Zoom lens, 5 elements, 199.7 to 189.8 mm, f/8

- lens: US5270864A/embodiment-6
- source: US5270864A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 199.7 to 189.8
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -1 to -0.64

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in copying
apparatus". It has 5 elements with spherical surfaces only. The focal length is 199.7 to 189.8 mm at
f/8, at a magnification of -1 to -0.64. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d8 | d10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 199.7 | 8 | not given | 394.809 | -1 | 0.5 | 5.8 | 372.90153 |
| 2 | not given | 8 | not given | 323.53 | -1.41 | 3.56 | 8.86 | 438.05926 |
| 3 | 189.8 | 8 | not given | 476.604 | -0.64 | 5.69 | 10.98 | 280.733177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103 | 5 | 1.67 / 39.2 | element 1 |
| 2 | -205 | d2 | air |  |
| 3 | 44 | 8.5 | 1.7725 / 49.8 | element 2 |
| 4 | 113.01 | 3.4 | air |  |
| 5 | -487.3 | 3.6 | 1.6259 / 35.7 | element 3 |
| 6 | 38.74 | 5.6 | air |  |
| 7 | 76.94 | 5 | 1.765 / 46.3 | element 4 |
| 8 | -123.46 | d8 | air |  |
| 9 | 205 | 5 | 1.67 / 39.2 | element 5 |
| 10 | 103 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 199.7 | mm | 0.799 | printed | lens table of Embodiment 6 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1 |  | 0.5 | printed | lens table of Embodiment 6 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1.41 |  | 0.0141 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 189.8 | mm | 0.759 | printed | lens table of Embodiment 6 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.64 |  | 0.0064 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: its distance is not printed; it is calculated from the magnification. The table prints -1
  to -0.64 for the first and the last position. For the middle position the text names a drawing at
  -1.41, and with that value the distance from object to image is the same at all three positions,
  so it was taken.
