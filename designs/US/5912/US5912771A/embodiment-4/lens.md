# Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.4 to 3.2

- lens: US5912771A/embodiment-4
- source: US5912771A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 13.2
- f_number: 2.4 to 3.2
- half_field_deg: 29.2 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 4.61 to 13.2 mm at f/2.4 to 3.2, with a
half field of 29.2 to 10.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 2.4 | 29.2 | 1.76 | 8.24 | 6.3 | 1.3 | -0.005376 |
| 2 | 8 | 2.7 | 17.2 | 6.14 | 3.86 | 4.52 | 3.08 | -0.007307 |
| 3 | 13.2 | 3.2 | 10.7 | 7.91 | 2.09 | 1.51 | 6.09 | -0.003819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.093 | 3.02 | 1.48749 / 70.2 | element 1 |
| 2 | 1100 | d2 | air |  |
| 3 | 19.175 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 4.194 | 2.04 | air |  |
| 5 | -14.266 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 63.482 | 0.1 | air |  |
| 7 | 9.1 | 1.57 | 1.84666 / 23.8 | element 4 |
| 8 | 26.36 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 11.05 | 1.83 | 1.804 / 46.6 | 9 in the patent, element 5 |
| 11 | -22.8 | 0.1 | air | 10 in the patent |
| 12 | 7.547 | 2.74 | 1.51633 / 64.1 | 11 in the patent, element 6 |
| 13 | -7.547 | 1 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 99.02 | 1.82 | air | 13 in the patent |
| 15 | 18.39 | 1 | 1.80518 / 25.4 | 14 in the patent, element 8 |
| 16 | 4 | 1.48 | air | 15 in the patent |
| 17 | 6.818 | 2.12 | 1.74077 / 27.8 | 16 in the patent, element 9 |
| 18 | -31.3 | d18 | air | 17 in the patent |
| 19 | infinity | 3.14 | 1.51633 / 64.1 | 18 in the patent |
| 20 | infinity | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.37 | mm | 0.0135 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.37 | mm | 0.0135 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.37 | mm | 0.0135 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 5.14348),
  `bf_3` (calculated -0.00381909). The patent means something else, or the number was misread.
