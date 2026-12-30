# Zoom lens, 7 elements, 2.85 to 5.5 mm, f/2 to 2.6

- lens: US7251080B2/embodiment-5
- source: US7251080B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.85 to 5.5
- f_number: 2 to 2.6
- half_field_deg: 49 to 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 2.85 to 5.5 mm at f/2 to 2.6, with a half field of 49
to 24.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.64 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 2.85 | 2 | 49 | 12.02 | 1 | 2.279764 |
| 2 | 5.5 | 2.6 | 24.2 | 3.25 | 3.13 | 2.276912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.45 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 4.413 | 3.54 | air |  |
| 3 | -17.012 | 0.6 | 1.85 / 42.8 | element 2 |
| 4 | 38.217 | 0.24 | air |  |
| 5 | 13.677 | 1.2 | 1.84666 / 23.8 | element 3 |
| 6 | 99.368 | d6 | air |  |
| 7 | 54.508 | 1.1 | 1.834 / 37.2 | element 4 |
| 8 | -10.737 | 0.1 | air |  |
| 9 | 4.085 | 1.91 | 1.55911 / 63.9 | element 5 |
| 10 | -20.12 | 0.24 | air |  |
| 11 | -11.196 | 2.3 | 1.85 / 24.1 | element 6 |
| 12 | 3.759 | 0.55 | air |  |
| 13 | 11.684 | 1.21 | 1.85 / 43.5 | element 7 |
| 14 | -9.377 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.85 | mm | 0.0114 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.95 | mm | 0.0158 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.08 | mm | 0.0243 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
