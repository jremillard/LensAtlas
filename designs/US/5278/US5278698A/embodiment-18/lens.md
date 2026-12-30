# Zoom projection lens, 5 elements, 80 to 120 mm, f/4.8 to 6

- lens: US5278698A/embodiment-18
- source: US5278698A
- example: Embodiment 18, in text.md
- type: zoom projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 4.8 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/4.8 to
6. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 80 | 4.8 | not given | 90.81 | 170.014863 |
| 2 | 120 | 6 | not given | 44.686 | 212.503615 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.412 | 3 | 1.7432 / 49.3 | element 1 |
| 2 | 363.187 | 24.97 | air |  |
| 3 | -56.778 | 4.07 | 1.78472 / 25.7 | element 2 |
| 4 | -47.163 | d4 | air |  |
| 5 | 85.274 | 5 | 1.60342 / 38 | element 3 |
| 6 | 2174.229 | 17.38 | air |  |
| 7 | 80.756 | 2.5 | 1.80518 / 25.4 | element 4 |
| 8 | 40.935 | 9 | 1.48749 / 70.2 | element 5 |
| 9 | -1077.823 | d9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 18 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 170 | mm | 0.68 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 18 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 212.47 | mm | 0.85 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm moves independently of the third group. In the wide
  position it lies 0.94 times the focal length in front of the last surface (condition 10).
- Close objects: the patent also prints d4 for a magnification of -0.017 in the wide and -0.067 in
  the tele position.
