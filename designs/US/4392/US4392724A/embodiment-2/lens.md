# Telephoto lens, 9 elements, 105.187 mm, f/2.8

- lens: US4392724A/embodiment-2
- source: US4392724A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 105.187
- f_number: 2.8
- half_field_deg: 11.605
- wavelength_um: 0.5876
- reading: program
- magnification: -0.5

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system capable of short distance
photography". It has 9 elements with spherical surfaces only. The focal length is 105.187 mm at
f/2.8, with a half field of 11.605 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.5 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d11 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 105.187 | 2.8 | 11.605 | infinity | not given | 14.4023 | 4.8129 | 42.34549 |
| 2 | not given | not given | not given | 265.1865 | -0.5 | 21.0977 | 31.0537 | 42.344652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.669 | 4.15 | 1.76684 / 46.8 | element 1 |
| 2 | -533.176 | 0.7 | air |  |
| 3 | 29.357 | 6.7 | 1.79668 / 45.5 | element 2 |
| 4 | 84.686 | 2.05 | air |  |
| 5 | 204.175 | 3.3 | 1.7552 / 27.6 | element 3 |
| 6 | 23.623 | d6 | air |  |
| 7 | -82.105 | 2.3 | 1.7552 / 27.6 | element 4 |
| 8 | 26.484 | 9.1 | 1.76684 / 46.8 | element 5 |
| 9 | -64.715 | 3 | air |  |
| 10 | -7971.249 | 4.3 | 1.713 / 54 | element 6 |
| 11 | -84.941 | d11 | air |  |
| 12 | -822.692 | 4 | 1.59507 / 35.5 | element 7 |
| 13 | -35.108 | 2 | air |  |
| 14 | -32.776 | 1.8 | 1.79668 / 45.5 | element 8 |
| 15 | 51.278 | 1.8 | air |  |
| 16 | 43.213 | 5 | 1.59507 / 35.5 | element 9 |
| 17 | 168888.708 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105.187 | mm | 0.421 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance and the magnification of position 2 are printed in the description of the
  figures and in the head of the table.
