# Zoom lens, 8 elements, 0.99234 to 1 mm, f/2.8

- lens: US4025170A/embodiment-3
- source: US4025170A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.99234 to 1
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle objective lens".
It has 8 elements with spherical surfaces only. The focal length is 0.99234 to 1 mm at f/2.8, with a
half field of 38 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | magnification | object distance | F-number | half field (deg) | d4 | d8 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | infinity | 2.8 | 38 | 0.30565 | 0.15683 | 1.280952 |
| 2 | 0.99234 | -0.134 | 7.13552 | not given | not given | 0.36881 | 0.09368 | 1.408303 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8596 | 0.14035 | 1.60311 / 60.7 | element 1 |
| 2 | infinity | 0.03494 | air |  |
| 3 | 7.5094 | 0.06316 | 1.60729 / 49.3 | element 2 |
| 4 | 0.6628 | d4 | air |  |
| 5 | 4.0216 | 0.05263 | 1.60729 / 49.3 | element 3 |
| 6 | 0.7421 | 0.16742 | air |  |
| 7 | 1.2428 | 0.10526 | 1.72342 / 38 | element 4 |
| 8 | -30.643 | d8 | air |  |
| 9 | 1.0579 | 0.3614 | 1.60311 / 60.7 | element 5 |
| 10 | -1.5508 | 0.33634 | air |  |
| 11 | -0.6291 | 0.03509 | 1.74077 / 27.8 | element 6 |
| 12 | 1.9835 | 0.01856 | air |  |
| 13 | -2.8834 | 0.09474 | 1.6935 / 53.3 | element 7 |
| 14 | -0.6405 | 0.00702 | air |  |
| 15 | 25.905 | 0.09123 | 1.6935 / 53.3 | element 8 |
| 16 | -1.0729 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent marks the two variable spaces with a star. Position 2 is its close setting, for which
  it prints the magnification -0.134; the object distance of 7.13552 was calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
