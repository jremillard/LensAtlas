# Zoom lens, 21 elements, 10 to 100 mm, f/1.6

- lens: US5097360A/example-1
- source: US5097360A
- example: Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 100
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens capable of changing a range of
variable focal length". It has 21 elements with spherical surfaces only. The focal length is 10 to
100 mm at f/1.6. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: not given. Use surface 19. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.6 | not given | 2.377 | 42.379 | 3.288 | 11.091873 |
| 2 | 100 | 1.6 | not given | 42.849 | 2.017 | 3.177 | 11.083574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5175 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 103.1 | 6 | air |  |
| 3 | 5175 | 7.64 | 1.43496 / 95.1 | element 2 |
| 4 | -115.35 | 0.15 | air |  |
| 5 | 88.5 | 12.14 | 1.49845 / 81.6 | element 3 |
| 6 | -166.67 | 0.15 | air |  |
| 7 | 52.77 | 8.73 | 1.69979 / 55.5 | element 4 |
| 8 | 139.59 | d8 | air |  |
| 9 | 61.1 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 18.76 | 3.8 | air |  |
| 11 | -63.98 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 82.33 | 3.76 | air |  |
| 13 | -16.14 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 307.48 | 3.2 | 1.93306 / 21.3 | element 8 |
| 15 | -28.88 | d15 | air |  |
| 16 | -26.19 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 29.28 | 3.7 | 1.81265 / 25.4 | element 10 |
| 18 | -786.13 | d18 | air |  |
| 19 | -152.07 | 5.58 | 1.51356 / 51 | element 11 |
| 20 | -27.28 | 0.1 | air |  |
| 21 | 3188.04 | 8.16 | 1.48915 / 70.2 | element 12 |
| 22 | -25.19 | 1.4 | 1.88814 / 40.8 | element 13 |
| 23 | -59.25 | 0.1 | air |  |
| 24 | 43.34 | 7.56 | 1.51356 / 51 | element 14 |
| 25 | -115.35 | 1.5 | 1.80811 / 46.6 | element 15 |
| 26 | 316.78 | 16.41 | air |  |
| 27 | 71.33 | 6.66 | 1.48915 / 70.2 | element 16 |
| 28 | -213.23 | 0.15 | air |  |
| 29 | -8123.7 | 1.5 | 1.83932 / 37.2 | element 17 |
| 30 | 43.07 | 11.72 | 1.48915 / 70.2 | element 18 |
| 31 | -62.54 | 0.15 | air |  |
| 32 | 91.45 | 9.7 | 1.51313 / 60.5 | element 19 |
| 33 | -32.98 | 1.4 | 1.83932 / 37.2 | element 20 |
| 34 | -83.22 | 0.15 | air |  |
| 35 | 61.24 | 5.65 | 1.48915 / 70.2 | element 21 |
| 36 | -1251.93 | 3.4 | air |  |
| 37 | infinity | 55.5 | 1.51825 / 64.1 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the zoom section and the fixed relay lens.
- The patent also prints a second rear part, which changes the range to 20 to 200 mm at f/3.15.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.81265 / 25.4 is the glass with 1.80519
  at the d line.
