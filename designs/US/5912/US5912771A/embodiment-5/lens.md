# Zoom lens, 8 elements, 4.61 to 13.2 mm, f/2.2 to 2.8

- lens: US5912771A/embodiment-5
- source: US5912771A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 13.2
- f_number: 2.2 to 2.8
- half_field_deg: 29.1 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 4.61 to 13.2 mm at f/2.2 to 2.8, with a
half field of 29.1 to 10.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 2.2 | 29.1 | 1.74 | 8.03 | 4.73 | 1.5 | -0.002937 |
| 2 | 8 | 2.5 | 17.1 | 6.3 | 3.47 | 3.21 | 3.02 | 0.001604 |
| 3 | 13.2 | 2.8 | 10.6 | 8.58 | 1.2 | 0.79 | 5.44 | -0.005376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.78 | 3.08 | 1.48749 / 70.2 | element 1 |
| 2 | 168.9 | d2 | air |  |
| 3 | 14.53 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 4.08 | 2.07 | air |  |
| 5 | -13.31 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 35.862 | 0.1 | air |  |
| 7 | 9.471 | 1.55 | 1.84666 / 23.8 | element 4 |
| 8 | 42.8 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 34.106 | 1.68 | 1.804 / 46.6 | 9 in the patent, element 5 |
| 11 | -13.12 | 0.1 | air | 10 in the patent |
| 12 | 5.743 | 3.54 | 1.60311 / 60.7 | 11 in the patent, element 6 |
| 13 | -8.178 | 2.92 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 4 | 1.55 | air | 13 in the patent |
| 15 | 8.583 | 2.32 | 1.7552 / 27.5 | 14 in the patent, element 8 |
| 16 | -11.891 | d16 | air | 15 in the patent |
| 17 | infinity | 3.14 | 1.51633 / 64.1 | 16 in the patent |
| 18 | infinity | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.57 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.57 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.57 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 5.09239),
  `bf_3` (calculated -0.00537642). The patent means something else, or the number was misread.
