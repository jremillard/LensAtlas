# Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5

- lens: US5644435A/embodiment-4
- source: US5644435A
- example: Embodiment 4, in text.md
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
| 1 | 117 | 4.5 | 24.57 | 3718.5 | -0.0315 | 44.39 | 190.9915 |
| 2 | 152.1 | 4.5 | not given | 3717.3 | -0.04137 | 18.3 | 226.0664 |
| 3 | 187.2 | 4.5 | 15.7 | 3716.2 | -0.05144 | 2 | 261.8357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.40889 | 3.8 | 1.743999 / 44.87 | element 1 |
| 2 | 47.3828 | 5.77 | air |  |
| 3 | 69.10868 | 3.8 | 1.743999 / 44.87 | element 2 |
| 4 | 55.77233 | 13.35 | air |  |
| 5 | -215.22899 | 3.8 | 1.717 / 47.98 | element 3 |
| 6 | 157.62753 | 0.3 | air |  |
| 7 | 75.68153 | 8 | 1.698944 / 30.05 | element 4 |
| 8 | 689.68823 | d8 | air |  |
| 9 | 167.22555 | 6 | 1.650201 / 55.74 | element 5 |
| 10 | -380.66395 | 0.3 | air |  |
| 11 | 80.08665 | 5 | 1.589002 / 48.54 | element 6 |
| 12 | 193.65097 | 20.03 | air |  |
| 13 | infinity | 5.06 | air | stop |
| 14 | -65.18179 | 3.8 | 1.756897 / 31.8 | element 7 |
| 15 | 128.38192 | 5.63 | air |  |
| 16 | -156.34279 | 7.68 | 1.612717 / 58.58 | element 8 |
| 17 | -73.20968 | 0.3 | air |  |
| 18 | 288.32988 | 8 | 1.589128 / 61.25 | element 9 |
| 19 | -65.44143 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 152.1 | mm | 0.608 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 187.2 | mm | 0.749 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | distance of the image from the last surface of the table | position 1 | 190.8 | mm | 0.763 | printed | BFw in Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table starts at the screen. The patent prints the magnifications 31.75 and 19.44 from the
  panel to the screen; the object distances and the last thickness are calculated from them. The
  screen then stands still while the lens zooms. For the middle position the mean distance is used.
