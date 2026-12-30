# Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5

- lens: US5644435A/embodiment-7
- source: US5644435A
- example: Embodiment 7, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 117 to 187.2
- f_number: 4.5
- half_field_deg: 24.57 to 15.7
- magnification: -0.0315 to -0.05144
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 9 elements with spherical surfaces only. The focal length
is 117 to 187.2 mm at f/4.5, with a half field of 24.57 to 15.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 117 | 4.5 | 24.57 | 3720.6 | -0.0315 | 42.77 | 191.1517 |
| 2 | 152.1 | 4.5 | not given | 3719.6 | -0.04137 | 17.68 | 226.9702 |
| 3 | 187.2 | 4.5 | 15.7 | 3718.6 | -0.05144 | 2 | 263.5114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.95091 | 3.8 | 1.806 / 40.7 | element 1 |
| 2 | 46.71 | 6.54 | air |  |
| 3 | 76.17801 | 3.8 | 1.806 / 40.7 | element 2 |
| 4 | 63.1413 | 12.07 | air |  |
| 5 | -170.3138 | 3.8 | 1.713 / 53.9 | element 3 |
| 6 | 165.03217 | 0.3 | air |  |
| 7 | 81.14941 | 8 | 1.719396 / 28.49 | element 4 |
| 8 | -2447.83496 | d8 | air |  |
| 9 | 170.76007 | 6 | 1.650846 / 57.81 | element 5 |
| 10 | -341.42588 | 0.3 | air |  |
| 11 | 78.30954 | 5 | 1.550768 / 60.14 | element 6 |
| 12 | 251.11868 | 19.53 | air |  |
| 13 | infinity | 5.02 | air | stop |
| 14 | -67.60575 | 3.8 | 1.793252 / 30.22 | element 7 |
| 15 | 132.56695 | 5.9 | air |  |
| 16 | -139.05902 | 7.07 | 1.62 / 60.3 | element 8 |
| 17 | -76.64631 | 0.3 | air |  |
| 18 | 549.48221 | 8 | 1.675587 / 56.1 | element 9 |
| 19 | -66.20626 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 152.1 | mm | 0.608 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 187.2 | mm | 0.749 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | distance of the image from the last surface of the table | position 1 | 191 | mm | 0.764 | printed | BFw in Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table starts at the screen. The patent prints the magnifications 31.75 and 19.44 from the
  panel to the screen; the object distances and the last thickness are calculated from them. The
  screen then stands still while the lens zooms. For the middle position the mean distance is used.
