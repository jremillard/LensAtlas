# Telephoto lens, 7 elements, 105 mm, f/2.6

- lens: US4392724A/embodiment-5
- source: US4392724A
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 105
- f_number: 2.6
- half_field_deg: 11.625
- wavelength_um: 0.5876
- reading: program
- magnification: -0.525

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system capable of short distance
photography". It has 7 elements with spherical surfaces only. The focal length is 105 mm at f/2.6,
with a half field of 11.625 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | s6 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 105 | 2.6 | 11.625 | infinity | not given | 14.501 | 9.751 | 3.043 | 72.80111 |
| 2 | not given | not given | not given | 261.408 | -0.525 | 29.796 | 25.046 | 48.715 | 72.798634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.568 | 6.08 | 1.77279 / 49.4 | element 1 |
| 2 | -2677.35 | 0.19 | air |  |
| 3 | 40.437 | 10.118 | 1.84042 / 43.3 | element 2 |
| 4 | 93.003 | 1.9 | air |  |
| 5 | 194.456 | 2.85 | 1.75692 / 31.7 | element 3 |
| 6 | 31.06 | d6 | air |  |
| 7 | -35.65 | 1.853 | 1.71736 / 29.5 | element 4 |
| 8 | infinity | 9.738 | 1.78797 / 47.5 | element 5 |
| 9 | -43.01 | 0.19 | air |  |
| 10 | 1009.388 | 7.79 | 1.84042 / 43.3 | element 6 |
| 11 | -105.762 | d11 | air |  |
| 12 | 244.557 | 2 | 1.4645 / 65.8 | element 7 |
| 13 | 137.036 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification | position 2 | -0.525 |  | 0.005 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance and the magnification of position 2 are printed in the description of the
  figures and in the head of the table.
