# Telephoto lens, 11 elements, 105.187 mm, f/2.8

- lens: US4392724A/embodiment-3
- source: US4392724A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 11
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
photography". It has 11 elements with spherical surfaces only. The focal length is 105.187 mm at
f/2.8, with a half field of 11.605 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.5 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d11 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 105.187 | 2.8 | 11.605 | infinity | not given | 9.8444 | 2.5291 | 42.947301 |
| 2 | not given | not given | not given | 268.6618 | -0.5 | 16.5398 | 28.7699 | 42.947647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.231 | 4.15 | 1.76684 / 46.8 | element 1 |
| 2 | 663.375 | 0.7 | air |  |
| 3 | 31.99 | 6.7 | 1.76684 / 46.8 | element 2 |
| 4 | 79.989 | 4 | 1.58267 / 46.5 | element 3 |
| 5 | -177.053 | 3.3 | 1.7552 / 27.6 | element 4 |
| 6 | 23.92 | d6 | air |  |
| 7 | -43.896 | 8 | 1.67003 / 47.1 | element 5 |
| 8 | -58.056 | 3 | air |  |
| 9 | 309.188 | 2 | 1.71736 / 29.5 | element 6 |
| 10 | 63.787 | 4 | 1.7335 / 51.1 | element 7 |
| 11 | -63.636 | d11 | air |  |
| 12 | -111.194 | 4 | 1.66755 / 42 | element 8 |
| 13 | -53.353 | 2 | air |  |
| 14 | -113.983 | 1.8 | 1.80218 / 44.7 | element 9 |
| 15 | 45.948 | 1.8 | air |  |
| 16 | 41.777 | 6 | 1.66446 / 35.9 | element 10 |
| 17 | -130.887 | 4.6 | air |  |
| 18 | -40.915 | 2 | 1.79631 / 41 | element 11 |
| 19 | -109.967 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105.187 | mm | 0.421 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance and the magnification of position 2 are printed in the description of the
  figures and in the head of the table.
