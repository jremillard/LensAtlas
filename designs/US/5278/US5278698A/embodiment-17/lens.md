# Zoom projection lens, 6 elements, 80 to 120 mm, f/4.8 to 5.9

- lens: US5278698A/embodiment-17
- source: US5278698A
- example: Embodiment 17, in text.md
- type: zoom projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 4.8 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/4.8 to
5.9. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 80 | 4.8 | not given | 73.4 | 163.074874 |
| 2 | 120 | 5.9 | not given | 25.97 | 208.255572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.323 | 3 | 1.67 / 57.3 | element 1 |
| 2 | 134.482 | 55 | air |  |
| 3 | -62.394 | 6.83 | 1.74077 / 27.8 | element 2 |
| 4 | -58.887 | d4 | air |  |
| 5 | 123.46 | 7.01 | 1.48749 / 70.2 | element 3 |
| 6 | -273.751 | 0.88 | air |  |
| 7 | 47.604 | 5.78 | 1.64769 / 33.8 | element 4 |
| 8 | 134.384 | 13.18 | air |  |
| 9 | 472.302 | 2.5 | 1.80518 / 25.4 | element 5 |
| 10 | 42.972 | 8 | air |  |
| 11 | 74.664 | 6.6 | 1.48749 / 70.2 | element 6 |
| 12 | -190.947 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 163 | mm | 0.652 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 208.16 | mm | 0.833 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm moves independently of the third group. In the wide
  position it lies 0.87 times the focal length in front of the last surface (condition 10).
- Close objects: the patent also prints d4 for a magnification of -0.017 in the wide and -0.067 in
  the tele position.
