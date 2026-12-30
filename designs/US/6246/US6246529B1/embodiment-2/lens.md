# Zoom lens, 12 elements, 20.6 to 34 mm, f/4

- lens: US6246529B1/embodiment-2
- source: US6246529B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.6 to 34
- f_number: 4
- half_field_deg: 47.8 to 32.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 12 elements and one aspheric surface. The focal length is 20.6 to 34 mm at f/4, with a half
field of 47.8 to 32.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4 | 47.8 | 15.704 | 7.823 | 36.89797 |
| 2 | 34 | 4 | 32.8 | 1.2 | 2.892 | 54.053712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.958 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 18.055 | 7.133 | air |  |
| 3 | 77.021 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 23.434 | 0.28 | 1.53256 / 45.9 | element 3 |
| 5 | 18.523 | 9.645 | air | asphere |
| 6 | 37.751 | 3.237 | 1.84666 / 23.8 | element 4 |
| 7 | 85.635 | d7 | air |  |
| 8 | 44.844 | 5.556 | 1.51742 / 52.4 | element 5 |
| 9 | -24.795 | 0.912 | air |  |
| 10 | -23.374 | 1.5 | 1.8061 / 40.9 | element 6 |
| 11 | -57.231 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop in the patent, stop |
| 13 | 40.468 | 7 | 1.57099 / 50.8 | 12 in the patent, element 7 |
| 14 | -47.043 | 0.1 | air | 13 in the patent |
| 15 | 26.971 | 4.522 | 1.48749 / 70.2 | 14 in the patent, element 8 |
| 16 | -26.971 | 1.5 | 1.83481 / 42.7 | 15 in the patent, element 9 |
| 17 | 52.869 | 5.053 | air | 16 in the patent |
| 18 | 58.927 | 2 | 1.84666 / 23.8 | 17 in the patent, element 10 |
| 19 | 23.385 | 1.307 | air | 18 in the patent |
| 20 | -377.425 | 2.467 | 1.6516 / 58.5 | 19 in the patent, element 11 |
| 21 | -29.833 | 0.1 | air | 20 in the patent |
| 22 | -66.632 | 1.868 | 1.6516 / 58.5 | 21 in the patent, element 12 |
| 23 | -42.526 | d23 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.128E-06 | -2.723E-08 | -1.768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.9 | mm | 0.148 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.06 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
