# Zoom lens, 11 elements, 20.6 to 34.01 mm, f/4

- lens: US6246529B1/embodiment-5
- source: US6246529B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.6 to 34.01
- f_number: 4
- half_field_deg: 47.8 to 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 11 elements and 2 aspheric surfaces. The focal length is 20.6 to 34.01 mm at f/4, with a half
field of 47.8 to 32.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4 | 47.8 | 14.851 | 8.485 | 36.909249 |
| 2 | 34.01 | 4 | 32.6 | 1.2 | 1.4 | 53.149395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.9 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 17.929 | 7.3 | air |  |
| 3 | 71.7 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 24.6 | 0.28 | 1.53256 / 45.9 | element 3 |
| 5 | 19.581 | 8.93 | air | asphere |
| 6 | 37.35 | 3.05 | 1.84666 / 23.8 | element 4 |
| 7 | 84.318 | d7 | air |  |
| 8 | 56.405 | 5 | 1.51742 / 52.4 | element 5 |
| 9 | -23.707 | 1.5 | 1.804 / 46.6 | element 6 |
| 10 | -59.155 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop in the patent, stop |
| 12 | infinity | 2.73 | 1.61772 / 49.8 | 11 in the patent, element 7 |
| 13 | -33.209 | 0.1 | air | 12 in the patent |
| 14 | 24.406 | 5.4 | 1.48749 / 70.2 | 13 in the patent, element 8 |
| 15 | -24.406 | 1.5 | 1.8061 / 40.9 | 14 in the patent, element 9 |
| 16 | 135 | 8.38 | air | 15 in the patent |
| 17 | 46.238 | 2.08 | 1.84666 / 23.8 | 16 in the patent, element 10 |
| 18 | 21.5 | 1.73 | air | 17 in the patent |
| 19 | -139 | 3 | 1.58913 / 61.2 | 18 in the patent, element 11 |
| 20 | -22.003 | d20 | air | 19 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.67E-06 | -1.87E-08 | -8.47E-11 |
| 20 | 0 | 2.53E-06 | -6.23E-09 | -2.97E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.9 | mm | 0.148 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 34.01 | mm | 0.136 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.15 | mm | 0.213 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
