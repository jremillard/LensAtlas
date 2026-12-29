# Zoom lens, 9 elements, 39 to 62 mm, f/3.6 to 4.4

- lens: US4701033A/embodiment-2
- source: US4701033A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.6 to 4.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 9 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.6 to 4.4. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.6 | not given | 2.5 | 6.737 | 16.607 | 6.382585 |
| 2 | 50 | 4.1 | not given | 8.34 | 4.744 | 10.899 | 14.084104 |
| 3 | 62 | 4.4 | not given | 15.113 | 3 | 6.144 | 20.582935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.381 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 18.744 | 1.2 | air |  |
| 3 | 19.027 | 7.5 | 1.6968 / 56.47 | element 2 |
| 4 | 52.853 | d4 | air |  |
| 5 | -48.477 | 1.3 | 1.7725 / 49.77 | element 3 |
| 6 | 23.059 | 2 | 1.75 / 25.14 | element 4 |
| 7 | 67.373 | d7 | air |  |
| 8 | 36.842 | 1.916 | 1.7725 / 49.77 | element 5 |
| 9 | -58.631 | 0.5 | air |  |
| 10 | 18.67 | 2.1 | 1.713 / 53.93 | element 6 |
| 11 | 128.442 | 0.5 | air |  |
| 12 | -51.64 | 1.788 | 1.80518 / 25.43 | element 7 |
| 13 | 20.053 | 2.156 | air |  |
| 14 | 131.077 | 3.115 | 1.67339 / 29.25 | element 8 |
| 15 | -24.762 | d15 | air |  |
| 16 | -23.062 | 2.5 | 1.7725 / 49.77 | element 9 |
| 17 | -97.507 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 62 | mm | 0.248 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 7. The distance is not printed.
